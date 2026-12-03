"""卡券脚本发货执行器（Python 脚本类型的动态发货内容）。

设计要点:
    - 独立子进程执行，父进程**不** eval/exec 任何用户代码。
    - 订单上下文以 JSON 从 stdin 传入；脚本把发货内容 print 到 stdout，调试信息写 stderr。
    - 用 subprocess.Popen + asyncio.to_thread，而非 asyncio.create_subprocess_exec：
      Windows 上后者依赖 ProactorEventLoop，而本项目多处运行期改写事件循环策略
      （cookies_refresh_service / browser 等），一旦回落到 SelectorEventLoop 会直接
      NotImplementedError。同步 Popen 与循环类型完全解耦。
    - 硬超时 + 杀进程树，全程禁止 shell=True。

脚本约定:
    stdin  : {"schema_version":1, "order_id":"...", ..., "order":{...}, "item":{...}}
    stdout : 全文即发货内容（\r\n 归一化 + 首尾 strip）
    stderr : 调试信息，仅在失败时截尾进日志
"""
from __future__ import annotations

import asyncio
import atexit
import json
import os
import re
import shutil
import signal
import subprocess
import sys
import threading
import time
import weakref
from collections import OrderedDict
from dataclasses import dataclass, field, replace
from pathlib import Path
from typing import Any, Dict, Optional

from loguru import logger

# ==================== 常量 ====================

SCHEMA_VERSION = 1

DEFAULT_TIMEOUT_SECONDS = 10
MAX_TIMEOUT_SECONDS = 30
MIN_TIMEOUT_SECONDS = 1

MAX_CODE_BYTES = 128 * 1024
MAX_FILE_BYTES = 512 * 1024
MAX_OUTPUT_CHARS = 32_000
STDERR_TAIL_CHARS = 1_000

MAX_CONCURRENCY = 4

RESULT_CACHE_TTL_SECONDS = 600
RESULT_CACHE_MAX_ENTRIES = 1_000

# 脚本自定义环境变量禁止覆盖的键（防止绕过编码与路径注入）
_ENV_DENYLIST = {
    "PYTHONPATH",
    "PYTHONHOME",
    "PYTHONSTARTUP",
    "PYTHONIOENCODING",
    "PYTHONUTF8",
    "PYTHONDONTWRITEBYTECODE",
    "PYTHONEXECUTABLE",
}
_ENV_KEY_PATTERN = re.compile(r"^[A-Za-z_][A-Za-z0-9_]*$")
_ENV_VALUE_MAX_CHARS = 2_048
_ENV_MAX_ITEMS = 20

_SUPPORTED_SOURCES = ("inline", "file")

# ==================== 项目根与运行期状态 ====================

_PROJECT_ROOT: Optional[Path] = None
_RUNNING_PIDS: set[int] = set()
_STATE_LOCK = threading.Lock()
_SEMAPHORES: "weakref.WeakKeyDictionary[Any, asyncio.Semaphore]" = weakref.WeakKeyDictionary()
_RESULT_CACHE: "OrderedDict[tuple, tuple[float, ScriptRunResult]]" = OrderedDict()


class ScriptConfigError(ValueError):
    """脚本配置不合法（配置层错误，非执行错误）。"""


# ==================== 配置模型 ====================


@dataclass(frozen=True)
class ScriptConfig:
    """脚本类型卡券的配置。"""

    source: str = "inline"
    code: str = ""
    path: str = ""
    timeout_seconds: int = DEFAULT_TIMEOUT_SECONDS
    python: str = ""
    cwd: str = ""
    env: Dict[str, str] = field(default_factory=dict)
    output_mode: str = "text"


@dataclass(frozen=True)
class ScriptRunResult:
    """脚本执行结果。ok=False 时 content 为 None，message 可直接展示给商家。"""

    ok: bool
    content: Optional[str]
    error_kind: Optional[str] = None
    message: str = ""
    stderr_tail: str = ""
    exit_code: Optional[int] = None
    elapsed_ms: int = 0


# ==================== 配置解析与校验 ====================


def parse_script_config(raw: Any) -> ScriptConfig:
    """把数据库里的 JSON 字符串 / dict / ScriptConfig 统一解析成 ScriptConfig。

    Raises:
        ScriptConfigError: 结构不合法（非 JSON、类型不对等）。
    """
    if isinstance(raw, ScriptConfig):
        return raw
    if raw is None or raw == "":
        raise ScriptConfigError("未配置脚本内容")
    if isinstance(raw, str):
        try:
            raw = json.loads(raw)
        except (TypeError, ValueError) as exc:
            raise ScriptConfigError(f"脚本配置不是合法 JSON：{exc}") from exc
    if not isinstance(raw, dict):
        raise ScriptConfigError("脚本配置必须是 JSON 对象")

    source = str(raw.get("source") or "inline").strip().lower()
    if source not in _SUPPORTED_SOURCES:
        raise ScriptConfigError(f"脚本来源只支持 {_SUPPORTED_SOURCES}，当前为 {source!r}")

    try:
        timeout_seconds = int(raw.get("timeout_seconds") or DEFAULT_TIMEOUT_SECONDS)
    except (TypeError, ValueError):
        raise ScriptConfigError("超时时间必须是整数秒") from None

    env_raw = raw.get("env") or {}
    if not isinstance(env_raw, dict):
        raise ScriptConfigError("环境变量必须是 JSON 对象")
    env: Dict[str, str] = {}
    for key, value in env_raw.items():
        key_text = str(key).strip()
        if not _ENV_KEY_PATTERN.match(key_text):
            raise ScriptConfigError(f"环境变量名不合法：{key_text!r}")
        if key_text.upper() in _ENV_DENYLIST:
            raise ScriptConfigError(f"环境变量 {key_text} 不允许覆盖")
        env[key_text] = "" if value is None else str(value)

    return ScriptConfig(
        source=source,
        code=str(raw.get("code") or ""),
        path=str(raw.get("path") or "").strip(),
        timeout_seconds=timeout_seconds,
        python=str(raw.get("python") or "").strip(),
        cwd=str(raw.get("cwd") or "").strip(),
        env=env,
        output_mode=str(raw.get("output_mode") or "text").strip().lower(),
    )


def validate_script_config(cfg: ScriptConfig, *, check_file: bool = True) -> None:
    """校验配置可用性。保存时与执行前各调一次。

    Args:
        cfg: 已解析的配置。
        check_file: 是否校验 file 模式的目标文件存在（保存时传 True）。
    Raises:
        ScriptConfigError: 任一项不合法。
    """
    if cfg.timeout_seconds < MIN_TIMEOUT_SECONDS or cfg.timeout_seconds > MAX_TIMEOUT_SECONDS:
        raise ScriptConfigError(
            f"超时时间必须在 {MIN_TIMEOUT_SECONDS}-{MAX_TIMEOUT_SECONDS} 秒之间，当前 {cfg.timeout_seconds}"
        )
    if cfg.output_mode not in ("text", ""):
        raise ScriptConfigError("输出模式暂只支持 text（stdout 全文即发货内容）")
    if len(cfg.env) > _ENV_MAX_ITEMS:
        raise ScriptConfigError(f"自定义环境变量最多 {_ENV_MAX_ITEMS} 个")
    for key, value in cfg.env.items():
        if len(value) > _ENV_VALUE_MAX_CHARS:
            raise ScriptConfigError(f"环境变量 {key} 的值过长（上限 {_ENV_VALUE_MAX_CHARS} 字符）")

    if cfg.source == "inline":
        if not cfg.code.strip():
            raise ScriptConfigError("脚本代码不能为空")
        if "\x00" in cfg.code:
            raise ScriptConfigError("脚本代码包含非法空字节")
        code_bytes = len(cfg.code.encode("utf-8"))
        if code_bytes > MAX_CODE_BYTES:
            raise ScriptConfigError(f"脚本代码过大（{code_bytes} 字节，上限 {MAX_CODE_BYTES}）")
        try:
            compile(cfg.code, "<card-script>", "exec")
        except SyntaxError as exc:
            raise ScriptConfigError(
                f"脚本语法错误：第 {exc.lineno} 行 {exc.msg}"
            ) from exc
    else:
        if not cfg.path:
            raise ScriptConfigError("请填写脚本文件路径")
        script_path = _resolve_script_path(cfg.path)
        if script_path.suffix.lower() != ".py":
            raise ScriptConfigError("脚本文件必须是 .py")
        if check_file:
            if not script_path.is_file():
                raise ScriptConfigError(f"脚本文件不存在：{script_path}")
            size = script_path.stat().st_size
            if size > MAX_FILE_BYTES:
                raise ScriptConfigError(f"脚本文件过大（{size} 字节，上限 {MAX_FILE_BYTES}）")

    if cfg.python and not Path(cfg.python).expanduser().is_file():
        raise ScriptConfigError(f"指定的 Python 解释器不存在：{cfg.python}")
    if cfg.cwd and not _resolve_path(cfg.cwd).is_dir():
        raise ScriptConfigError(f"工作目录不存在：{cfg.cwd}")


# ==================== 订单上下文 → stdin payload ====================


def build_script_payload(
    order_context: Optional[Dict[str, Any]] = None,
    *,
    quantity: int = 1,
    index: int = 1,
    **extra: Any,
) -> Dict[str, Any]:
    """构造传给脚本的 stdin 数据。

    同时提供「扁平键」与「结构化视图」两种写法，脚本按需要取：
        ctx["order_id"]            ← 扁平，最省事
        ctx["order"]["order_id"]   ← 结构化，适合完整透传

    Args:
        order_context: 各发货路径已构造好的订单上下文（order_id/item_id/buyer_name 等）。
        quantity: 本次订单总发货数量。
        index: 当前是第几张（1-based），脚本可据此生成第 N 份卡密。
        **extra: 额外字段（account_id / chat_id / card_id / card_name 等），会覆盖同名键。
    Returns:
        可直接 json.dumps 的字典。
    """
    context = dict(order_context or {})

    def _text(value: Any) -> str:
        return "" if value is None else str(value)

    try:
        quantity_int = max(1, int(quantity or 1))
    except (TypeError, ValueError):
        quantity_int = 1
    try:
        index_int = max(1, int(index or 1))
    except (TypeError, ValueError):
        index_int = 1

    payload: Dict[str, Any] = {
        "schema_version": SCHEMA_VERSION,
        "order_id": _text(context.get("order_id")),
        "item_id": _text(context.get("item_id")),
        "item_title": _text(context.get("item_title")),
        "buyer_name": _text(context.get("buyer_name")),
        "buyer_id": _text(context.get("buyer_id")),
        "seller_name": _text(context.get("seller_name")),
        "quantity": quantity_int,
        "index": index_int,
        "spec_name": _text(context.get("spec_name")),
        "spec_value": _text(context.get("spec_value")),
        "order_amount": _text(context.get("order_amount")),
        "chat_id": _text(context.get("chat_id")),
        "account_id": _text(context.get("account_id")),
        "card_id": "",
        "card_name": "",
        "now": time.strftime("%Y-%m-%dT%H:%M:%S%z"),
    }

    for key, value in extra.items():
        if value is None:
            continue
        payload[key] = value

    # 结构化视图（值一律字符串或数字，脚本不必判 None）
    payload["order"] = {
        "order_id": payload["order_id"],
        "amount": payload["order_amount"],
        "quantity": payload["quantity"],
        "index": payload["index"],
        "chat_id": payload["chat_id"],
    }
    payload["item"] = {
        "item_id": payload["item_id"],
        "title": payload["item_title"],
        "spec_name": payload["spec_name"],
        "spec_value": payload["spec_value"],
    }
    payload["buyer"] = {"buyer_id": payload["buyer_id"], "name": payload["buyer_name"]}
    payload["seller"] = {"name": payload["seller_name"], "account_id": payload["account_id"]}
    payload["account"] = {"account_id": payload["account_id"]}
    payload["spec"] = {"name": payload["spec_name"], "value": payload["spec_value"]}
    payload["card"] = {
        "id": payload.get("card_id"),
        "name": payload.get("card_name") or "",
        "type": "script",
    }
    return payload


# ==================== 对外执行入口 ====================


async def run_card_script(
    script_config: Any,
    payload: Dict[str, Any],
    *,
    card_id: Optional[int] = None,
    use_cache: bool = True,
) -> ScriptRunResult:
    """执行卡券脚本并返回发货内容。

    **本函数不会抛异常**，一切失败都收敛为 ScriptRunResult(ok=False)。

    Args:
        script_config: Card.script_config 原文（JSON 字符串或 dict）或 ScriptConfig。
        payload: build_script_payload 的产物。
        card_id: 卡券ID，仅用于日志与缓存隔离。
        use_cache: 是否允许命中 600 秒内的成功结果（仅 quantity==1 时生效）。
    Returns:
        ScriptRunResult。
    """
    started = time.monotonic()
    try:
        cfg = parse_script_config(script_config)
        validate_script_config(cfg)
    except ScriptConfigError as exc:
        return ScriptRunResult(False, None, "config", f"脚本配置无效：{exc}", "", None, _elapsed_ms(started))
    except Exception as exc:  # 配置解析的兜底，避免脏数据炸掉发货主流程
        logger.exception("[卡券脚本] 配置解析异常 card_id={}", card_id)
        return ScriptRunResult(False, None, "config", f"脚本配置解析异常：{exc}", "", None, _elapsed_ms(started))

    cache_key = _cache_key(card_id, payload) if use_cache else None
    if cache_key:
        cached = _cache_get(cache_key)
        if cached is not None:
            logger.info("[卡券脚本] 命中近期结果缓存 card_id={} order_id={}", card_id, payload.get("order_id"))
            return replace(cached, message="命中近期执行结果缓存")

    try:
        semaphore = _get_semaphore()
        async with semaphore:
            result = await asyncio.to_thread(_run_sync, cfg, payload, card_id)
    except Exception as exc:
        logger.exception("[卡券脚本] 调度异常 card_id={}", card_id)
        return ScriptRunResult(False, None, "spawn_error", f"脚本调度异常：{exc}", "", None, _elapsed_ms(started))

    if result.ok and cache_key:
        _cache_put(cache_key, result)

    log = logger.info if result.ok else logger.warning
    log(
        "[卡券脚本] card_id={} order_id={} ok={} exit={} 耗时={}ms 输出长度={} 原因={}",
        card_id,
        payload.get("order_id"),
        result.ok,
        result.exit_code,
        result.elapsed_ms,
        len(result.content or ""),
        result.message,
    )
    if not result.ok and result.stderr_tail:
        logger.warning("[卡券脚本] stderr 尾部 card_id={}: {}", card_id, result.stderr_tail)
    return result


# ==================== 同步执行（在线程池里跑） ====================


def _run_sync(cfg: ScriptConfig, payload: Dict[str, Any], card_id: Optional[int]) -> ScriptRunResult:
    """真正的子进程执行。同步实现，由 asyncio.to_thread 调用。"""
    started = time.monotonic()
    tmp_path: Optional[Path] = None
    proc: Optional[subprocess.Popen] = None

    try:
        python = _resolve_python(cfg.python)
        if not python:
            return _fail("spawn_error", "找不到可用的 Python 解释器，请在配置里指定解释器路径", started)

        if cfg.source == "inline":
            tmp_path = _write_temp_script(cfg.code, card_id)
            script_path = tmp_path
        else:
            script_path = _resolve_script_path(cfg.path)
            if not script_path.is_file():
                return _fail("config", f"脚本文件不存在：{script_path}", started)

        env = _build_env(cfg, card_id)
        cwd = _resolve_path(cfg.cwd) if cfg.cwd else _project_root()

        kwargs: Dict[str, Any] = {
            "cwd": str(cwd),
            "env": env,
            "stdin": subprocess.PIPE,
            "stdout": subprocess.PIPE,
            "stderr": subprocess.PIPE,
        }
        if os.name == "nt":
            kwargs["creationflags"] = (
                getattr(subprocess, "CREATE_NO_WINDOW", 0)
                | getattr(subprocess, "CREATE_NEW_PROCESS_GROUP", 0)
            )
        else:
            kwargs["start_new_session"] = True

        # 禁止 shell=True；禁止 -I/-E（会连带忽略 PYTHONPATH 与编码环境变量）
        proc = subprocess.Popen([python, "-X", "utf8", str(script_path)], **kwargs)
        with _STATE_LOCK:
            _RUNNING_PIDS.add(proc.pid)

        stdin_bytes = json.dumps(payload, ensure_ascii=False, default=str).encode("utf-8")

        try:
            stdout_bytes, stderr_bytes = proc.communicate(stdin_bytes, timeout=cfg.timeout_seconds)
        except subprocess.TimeoutExpired:
            _kill_tree(proc)
            try:
                stdout_bytes, stderr_bytes = proc.communicate(timeout=2)
            except Exception:
                stdout_bytes, stderr_bytes = b"", b""
            return ScriptRunResult(
                False,
                None,
                "timeout",
                f"脚本执行超时（超过 {cfg.timeout_seconds} 秒），已强制终止",
                _tail(_decode(stderr_bytes)),
                proc.returncode,
                _elapsed_ms(started),
            )

        exit_code = proc.returncode
        stderr_tail = _tail(_decode(stderr_bytes))

        if exit_code != 0:
            detail = ""
            if stderr_tail:
                last_line = stderr_tail.strip().splitlines()[-1] if stderr_tail.strip() else ""
                detail = f"：{last_line[:200]}" if last_line else ""
            return ScriptRunResult(
                False,
                None,
                "exit_code",
                f"脚本退出码 {exit_code}{detail}",
                stderr_tail,
                exit_code,
                _elapsed_ms(started),
            )

        content = _decode(stdout_bytes).replace("\r\n", "\n").strip()
        if not content:
            extra = f"（stderr: {stderr_tail[:200]}）" if stderr_tail else ""
            return ScriptRunResult(
                False,
                None,
                "empty_output",
                f"脚本没有向 stdout 输出任何内容{extra}",
                stderr_tail,
                exit_code,
                _elapsed_ms(started),
            )
        if len(content) > MAX_OUTPUT_CHARS:
            logger.warning(
                "[卡券脚本] card_id={} 输出过长({} 字符)已截断至 {}",
                card_id,
                len(content),
                MAX_OUTPUT_CHARS,
            )
            content = content[:MAX_OUTPUT_CHARS]

        return ScriptRunResult(True, content, None, "执行成功", stderr_tail, exit_code, _elapsed_ms(started))

    except ScriptConfigError as exc:
        return _fail("config", f"脚本配置无效：{exc}", started)
    except FileNotFoundError as exc:
        return _fail("spawn_error", f"脚本或解释器不存在：{exc}", started)
    except OSError as exc:
        return _fail("spawn_error", f"启动脚本进程失败：{exc}", started)
    except Exception as exc:  # 兜底，绝不向上抛
        logger.exception("[卡券脚本] 执行异常 card_id={}", card_id)
        return _fail("spawn_error", f"脚本执行异常：{exc}", started)
    finally:
        if proc is not None:
            with _STATE_LOCK:
                _RUNNING_PIDS.discard(proc.pid)
            if proc.poll() is None:  # 残留防护
                _kill_tree(proc)
        if tmp_path is not None:
            try:
                tmp_path.unlink(missing_ok=True)
            except OSError as exc:
                logger.warning("[卡券脚本] 临时脚本清理失败 {}: {}", tmp_path, exc)


# ==================== 内部工具 ====================


def _fail(error_kind: str, message: str, started: float) -> ScriptRunResult:
    return ScriptRunResult(False, None, error_kind, message, "", None, _elapsed_ms(started))


def _elapsed_ms(started: float) -> int:
    return int((time.monotonic() - started) * 1000)


def _decode(data: bytes) -> str:
    """字节解码：优先 UTF-8，回退 GBK（个别脚本自行改编码时不至于乱码），最后 replace。"""
    if not data:
        return ""
    for encoding in ("utf-8", "gbk"):
        try:
            return data.decode(encoding)
        except UnicodeDecodeError:
            continue
    return data.decode("utf-8", errors="replace")


def _tail(text: str) -> str:
    text = (text or "").strip()
    return text[-STDERR_TAIL_CHARS:] if len(text) > STDERR_TAIL_CHARS else text


def _project_root() -> Path:
    """解析项目根，按 环境变量 > 打包可执行文件 > 源码位置 > cwd 四级回退。"""
    global _PROJECT_ROOT
    if _PROJECT_ROOT is not None:
        return _PROJECT_ROOT

    candidates = []
    env_root = os.environ.get("XY_PROJECT_ROOT")
    if env_root:
        candidates.append(Path(env_root))
    if getattr(sys, "frozen", False) or "__compiled__" in globals():
        candidates.append(Path(sys.executable).resolve().parent)
    candidates.append(Path(__file__).resolve().parents[2])
    candidates.append(Path.cwd())

    for candidate in candidates:
        try:
            if candidate.is_dir():
                _PROJECT_ROOT = candidate
                logger.info("[卡券脚本] 项目根={} 解释器={}", _PROJECT_ROOT, sys.executable)
                return _PROJECT_ROOT
        except OSError:
            continue

    _PROJECT_ROOT = Path.cwd()
    return _PROJECT_ROOT


def _resolve_path(raw: str) -> Path:
    path = Path(raw).expanduser()
    return path if path.is_absolute() else (_project_root() / path)


def _resolve_script_path(raw: str) -> Path:
    return _resolve_path(raw)


def _resolve_python(configured: str) -> Optional[str]:
    """确定解释器：配置值 > 当前解释器 > PATH 里的 python。"""
    if configured:
        candidate = Path(configured).expanduser()
        if candidate.is_file():
            return str(candidate)
        return None

    executable = sys.executable or ""
    if executable and "python" in Path(executable).name.lower():
        return executable

    for name in ("python", "python3"):
        found = shutil.which(name)
        if found:
            return found
    return None


def _write_temp_script(code: str, card_id: Optional[int]) -> Path:
    """把内联代码写入临时 .py（UTF-8 字节），返回路径。"""
    import uuid

    directory = _project_root() / "runtime" / "card_scripts"
    try:
        directory.mkdir(parents=True, exist_ok=True)
    except OSError:
        import tempfile

        directory = Path(tempfile.gettempdir()) / "xy_card_scripts"
        directory.mkdir(parents=True, exist_ok=True)

    name = f"card{card_id or 0}_{uuid.uuid4().hex}.py"
    path = directory / name
    with open(path, "wb") as handle:
        handle.write(code.encode("utf-8"))
    return path


def _build_env(cfg: ScriptConfig, card_id: Optional[int]) -> Dict[str, str]:
    """继承父进程环境 + 注入编码/路径/数据库配置。"""
    env = os.environ.copy()

    # Windows 中文系统默认 cp936，不显式 UTF-8 时 print 中文必炸
    env["PYTHONUTF8"] = "1"
    env["PYTHONIOENCODING"] = "utf-8"
    env["PYTHONDONTWRITEBYTECODE"] = "1"

    root = str(_project_root())
    existing_path = env.get("PYTHONPATH")
    env["PYTHONPATH"] = root if not existing_path else os.pathsep.join([root, existing_path])
    env["XY_PROJECT_ROOT"] = root
    env["XY_SCRIPT_CARD_ID"] = str(card_id or "")

    # 子进程 cwd 是项目根，读不到服务目录下的 .env；必须显式注入数据库配置，
    # 否则 get_settings() 会回落到 localhost/root 连错库。
    try:
        from common.core.config import get_settings

        settings = get_settings()
        env.update(
            {
                "MYSQL_HOST": str(settings.mysql_host),
                "MYSQL_PORT": str(settings.mysql_port),
                "MYSQL_USER": str(settings.mysql_user),
                "MYSQL_PASSWORD": str(settings.mysql_password),
                "MYSQL_DATABASE": str(settings.mysql_database),
                "SYNC_DRIVER": str(settings.sync_driver),
                "ASYNC_DRIVER": str(settings.async_driver),
            }
        )
    except Exception as exc:  # 配置读取失败不应阻断，脚本仍可纯计算
        logger.warning("[卡券脚本] 注入数据库配置失败，脚本可能需要自行连接：{}", exc)

    env.update(cfg.env)
    return env


def _kill_tree(proc: subprocess.Popen) -> None:
    """terminate → 等 2 秒 → kill；Windows 再补 taskkill /T 清理孙进程。"""
    try:
        proc.terminate()
    except Exception:
        pass
    try:
        proc.wait(timeout=2)
        return
    except Exception:
        pass
    try:
        proc.kill()
    except Exception:
        pass
    if os.name == "nt":
        try:
            subprocess.run(
                ["taskkill", "/F", "/T", "/PID", str(proc.pid)],
                stdout=subprocess.DEVNULL,
                stderr=subprocess.DEVNULL,
                timeout=5,
                check=False,
            )
        except Exception:
            pass
    else:
        try:
            os.killpg(os.getpgid(proc.pid), signal.SIGKILL)
        except Exception:
            pass


def _get_semaphore() -> asyncio.Semaphore:
    """按事件循环隔离的信号量（项目内存在多个事件循环，跨循环 await 会报错）。"""
    loop = asyncio.get_running_loop()
    try:
        semaphore = _SEMAPHORES.get(loop)
    except TypeError:  # 极端情况下 loop 不可弱引用
        semaphore = None
    if semaphore is None:
        semaphore = asyncio.Semaphore(MAX_CONCURRENCY)
        try:
            _SEMAPHORES[loop] = semaphore
        except TypeError:
            pass
    return semaphore


# ---------- 结果缓存（幂等护栏） ----------


def _cache_key(card_id: Optional[int], payload: Dict[str, Any]) -> Optional[tuple]:
    """仅在「单张发货」时启用缓存：多数量场景每张内容必须不同。"""
    if not card_id:
        return None
    try:
        if int(payload.get("quantity") or 1) != 1:
            return None
    except (TypeError, ValueError):
        return None
    order_id = str(payload.get("order_id") or "")
    if not order_id:
        return None
    return (int(card_id), order_id, int(payload.get("index") or 1))


def _cache_get(key: tuple) -> Optional[ScriptRunResult]:
    with _STATE_LOCK:
        entry = _RESULT_CACHE.get(key)
        if entry is None:
            return None
        cached_at, result = entry
        if time.monotonic() - cached_at > RESULT_CACHE_TTL_SECONDS:
            _RESULT_CACHE.pop(key, None)
            return None
        _RESULT_CACHE.move_to_end(key)
        return result


def _cache_put(key: tuple, result: ScriptRunResult) -> None:
    with _STATE_LOCK:
        _RESULT_CACHE[key] = (time.monotonic(), result)
        _RESULT_CACHE.move_to_end(key)
        while len(_RESULT_CACHE) > RESULT_CACHE_MAX_ENTRIES:
            _RESULT_CACHE.popitem(last=False)


# ---------- 退出兜底 ----------


def _kill_all_running() -> None:
    if not _RUNNING_PIDS:
        return
    logger.warning("[卡券脚本] 进程退出，清理残留脚本进程: {}", len(_RUNNING_PIDS))
    for pid in list(_RUNNING_PIDS):
        if os.name == "nt":
            try:
                subprocess.run(
                    ["taskkill", "/F", "/T", "/PID", str(pid)],
                    stdout=subprocess.DEVNULL,
                    stderr=subprocess.DEVNULL,
                    timeout=5,
                    check=False,
                )
            except Exception:
                pass
        else:
            try:
                os.kill(pid, signal.SIGKILL)
            except Exception:
                pass


atexit.register(_kill_all_running)
