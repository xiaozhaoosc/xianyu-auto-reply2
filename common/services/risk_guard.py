"""
风控守卫（Risk Guard）

参考 goofish-openclaw-autoreply / goofish-cli 的风控防线设计，提供四层防护：
1. 风控熔断器（RiskCircuitBreaker）：命中 RGV587/FAIL_SYS_USER_VALIDATE 等风控信号后，
   暂停该账号的全部写操作（默认30分钟），比"静默失败"安全得多
2. 发送内容过滤器（SendContentFilter）：AI 回复发送前过滤外联词/异常文本，命中则拦截并转人工
3. 全局写操作限流器（WriteRateLimiter）：发消息/发货/擦亮共享每分钟限额（Redis 固定窗口）
4. 发送结果监控（SendResultMonitor）：统计窗口内消息拦截率（CSI_FORBID 等），超阈值自动触发熔断降频

状态存储在 Redis（key 带 TTL 自动过期），websocket/scheduler/backend-web 多进程共享。
Redis 不可用时所有检查自动放行（fail-open），不阻断业务。
"""
from __future__ import annotations

import random
import re
import time
from typing import List, Optional, Tuple

from loguru import logger

from common.core.config import get_settings
from common.db.redis_client import get_redis_client

# ==================== 风控信号判定 ====================
# 命中任一信号即触发熔断（与 xianyu_mtop / account_cooldown 的风控判定保持一致）
RISK_SIGNALS: Tuple[str, ...] = (
    "FAIL_SYS_USER_VALIDATE",
    "RGV587",
    "FAIL_SYS_ILLEGAL_ACCESS",
    "FAIL_BIZ_WUA_IS_MACHINE",
    "punish?x5sec",
    "哎哟喂",
    "被挤爆",
)


def is_risk_signal(text: Optional[str]) -> bool:
    """判断响应/错误文本是否命中风控信号（RGV587/验证/挤爆等）"""
    if not text:
        return False
    lowered = str(text).lower()
    return any(marker.lower() in lowered for marker in RISK_SIGNALS)


class RiskCircuitBreaker:
    """风控熔断器（Redis 共享，多进程可见）

    命中风控信号后暂停该账号的全部写操作一段时间（默认30分钟），
    避免继续用异常凭证硬撑触发更严厉的处罚（参考 goofish-openclaw-autoreply 的熔断策略）。
    """

    PREFIX = "risk:breaker:"

    async def trigger(
        self,
        account_id: str,
        reason: str,
        seconds: Optional[int] = None,
    ) -> None:
        """触发熔断：seconds 秒内该账号所有写操作被拒绝"""
        settings = get_settings()
        if not settings.risk_guard_enabled or not account_id:
            return
        duration = seconds if seconds and seconds > 0 else settings.risk_breaker_seconds
        try:
            client = await get_redis_client()
            key = f"{self.PREFIX}{account_id}"
            # value 记录触发原因（截断），TTL 即熔断时长，到期自动恢复
            await client.set(key, (reason or "触发风控")[:200], ex=duration)
            logger.warning(
                f"【风控熔断】账号 {account_id} 触发熔断 {duration // 60} 分钟: {reason}"
            )
        except Exception as e:
            logger.warning(f"【风控熔断】写入熔断状态失败（放行处理）: {e}")

    async def check(self, account_id: str) -> Tuple[bool, int, str]:
        """检查账号是否处于熔断期

        Returns:
            (是否被熔断, 剩余秒数, 原因)
        """
        settings = get_settings()
        if not settings.risk_guard_enabled or not account_id:
            return False, 0, ""
        try:
            client = await get_redis_client()
            key = f"{self.PREFIX}{account_id}"
            ttl = await client.ttl(key)
            if ttl is not None and ttl > 0:
                reason = await client.get(key) or "触发风控"
                return True, ttl, str(reason)
        except Exception as e:
            logger.debug(f"【风控熔断】读取熔断状态失败（放行处理）: {e}")
        return False, 0, ""

    async def reset(self, account_id: str) -> None:
        """手动解除熔断（如人工确认风控已解除后恢复该账号）"""
        if not account_id:
            return
        try:
            client = await get_redis_client()
            deleted = await client.delete(f"{self.PREFIX}{account_id}")
            if deleted:
                logger.info(f"【风控熔断】账号 {account_id} 熔断已手动解除")
        except Exception as e:
            logger.warning(f"【风控熔断】解除熔断失败: {e}")


# ==================== 发送内容过滤器 ====================
# 外联词/站外引流：闲鱼严禁引导站外交易，命中即拦截（参考 safe_mode 外联词守卫）
EXTERNAL_CONTACT_PATTERNS: List[Tuple[str, str]] = [
    (r"(微信|weixin|wechat|v信|wx号|vx号)[账户号码:：\s]*[a-zA-Z0-9_-]{4,}", "外联词：微信/WeChat"),
    (r"(qq|扣扣|企鹅)[账户号码:：\s]*\d{5,11}", "外联词：QQ"),
    (r"(支付宝|ali?pay)[账户号码:：\s]*[\dA-Za-z]{6,}", "外联词：支付宝"),
    (r"(银行卡|卡号)[账户号码:：\s]*\d{10,}", "外联词：银行卡"),
    (r"(转账|汇款)\s*(到|给|至)", "外联词：引导转账"),
    (r"(加|➕)\s*(微|vx|wx|q群|扣)", "外联词：诱导添加"),
    (r"(线下交易|货到付款|当面交易)", "外联词：站外交易"),
    (r"\b1[3-9]\d{9}\b", "外联词：手机号"),
]

# 异常文本：AI 输出异常（堆栈/思维链泄露/模型自述）不应发给买家
ABNORMAL_TEXT_PATTERNS: List[Tuple[str, str]] = [
    (r"traceback\s*\(most\s+recent\s+call\s+last\)", "异常文本：Python堆栈"),
    (r"</?think>", "异常文本：思维链泄露"),
    (r"as\s+an?\s+(ai|language\s+model)", "异常文本：模型自述"),
    (r"(exception|error)\s*[:：]\s*\w+", "异常文本：异常信息"),
]


class SendContentFilter:
    """发送内容过滤器（纯内存计算，无外部依赖）

    Fail-Closed 哲学：宁可少发，不可错发。
    命中外联词/异常文本/超长/空内容的回复一律拦截。
    """

    @staticmethod
    def check(text: Optional[str]) -> Tuple[bool, str]:
        """检查待发送文本

        Returns:
            (是否放行, 拦截原因；放行时为空字符串)
        """
        settings = get_settings()
        if not settings.risk_content_filter_enabled:
            return True, ""

        content = (text or "").strip()
        if not content:
            return False, "空内容"
        # 纯标点/空白/符号
        if not re.search(r"[\w\u4e00-\u9fff]", content):
            return False, "内容仅含标点或符号"
        # 超长拦截
        max_chars = settings.risk_content_max_chars
        if max_chars > 0 and len(content) > max_chars:
            return False, f"内容超长（{len(content)}>{max_chars} 字符）"
        # 异常文本
        for pattern, label in ABNORMAL_TEXT_PATTERNS:
            if re.search(pattern, content, re.IGNORECASE):
                return False, label
        # 外联词
        for pattern, label in EXTERNAL_CONTACT_PATTERNS:
            if re.search(pattern, content, re.IGNORECASE):
                return False, label
        return True, ""


# ==================== 全局写操作限流器 ====================
class WriteRateLimiter:
    """全局写操作限流器（Redis 固定窗口计数，参考 goofish-cli 令牌桶思路）

    所有写操作（发消息/发货/擦亮）共享每分钟限额，跨进程生效；
    risk_write_rate_per_minute <= 0 表示不限制。
    """

    PREFIX = "risk:writelimit:"

    async def acquire(self, action: str, account_id: str = "") -> Tuple[bool, str]:
        """获取一次写操作额度

        Args:
            action: 写操作类型（send_message/auto_reply/deliver/polish），仅用于日志
            account_id: 账号ID（仅用于日志）

        Returns:
            (是否放行, 拒绝原因；放行时为空字符串)
        """
        settings = get_settings()
        limit = settings.risk_write_rate_per_minute
        if not settings.risk_guard_enabled or limit <= 0:
            return True, ""
        try:
            client = await get_redis_client()
            # 固定分钟窗口：key 按分钟分桶，TTL 2 分钟自动过期
            bucket = int(time.time() // 60)
            key = f"{self.PREFIX}{bucket}"
            count = await client.incr(key)
            if count == 1:
                await client.expire(key, 120)
            if count > limit:
                logger.warning(
                    f"【写操作限流】{action} 被限流: 当前窗口 {count}/{limit} 每分钟"
                    f"{' 账号=' + account_id if account_id else ''}"
                )
                return False, f"全局写操作限流：每分钟上限 {limit} 次，请稍后重试"
        except Exception as e:
            logger.debug(f"【写操作限流】限流检查失败（放行处理）: {e}")
        return True, ""


# ==================== 发送结果监控 ====================
class SendResultMonitor:
    """发送结果监控（Redis 滑动窗口统计）

    基于 send_msg 已注册的 mid 响应，统计窗口内消息被服务端拦截的比例；
    拦截率超阈值（默认窗口内 ≥4 个样本且拦截率 ≥50%）自动触发熔断降频，
    拦截原因含风控信号（RGV587 等）时立即熔断。
    """

    PREFIX = "risk:sendmon:"
    # 滑动窗口（秒）：只统计最近 5 分钟内的发送结果
    WINDOW_SECONDS = 300

    async def report(self, account_id: str, blocked: bool, reason: str = "") -> bool:
        """上报一次发送结果，并在达到阈值时触发熔断

        拦截原因命中风控信号（RGV587 等）→ 立即熔断；
        窗口内样本数 ≥ min_samples 且拦截率 ≥ 阈值 → 熔断降频。

        Returns:
            是否触发了熔断
        """
        settings = get_settings()
        if not settings.risk_guard_enabled or not account_id:
            return False
        try:
            client = await get_redis_client()
            key_all = f"{self.PREFIX}{account_id}:all"
            key_blocked = f"{self.PREFIX}{account_id}:blocked"
            now = time.time()
            member = f"{now:.3f}:{random.randint(0, 999999)}"
            window_start = now - self.WINDOW_SECONDS

            # 拦截原因命中风控信号：立即熔断
            if blocked and is_risk_signal(reason):
                await risk_breaker.trigger(
                    account_id, f"发送响应命中风控信号: {reason}"
                )
                return True

            pipe = client.pipeline()
            pipe.zadd(key_all, {member: now})
            pipe.zremrangebyscore(key_all, 0, window_start)
            if blocked:
                pipe.zadd(key_blocked, {member: now})
                pipe.zremrangebyscore(key_blocked, 0, window_start)
            pipe.expire(key_all, self.WINDOW_SECONDS + 60)
            pipe.expire(key_blocked, self.WINDOW_SECONDS + 60)
            pipe.zcount(key_all, window_start, now)
            pipe.zcount(key_blocked, window_start, now)
            results = await pipe.execute()
            total = int(results[-2])
            blocked_count = int(results[-1])

            # 拦截率达到阈值：触发熔断降频
            min_samples = settings.risk_send_min_samples
            if blocked and total >= min_samples:
                rate = settings.risk_send_block_rate
                if blocked_count >= total * rate:
                    await risk_breaker.trigger(
                        account_id,
                        f"发送拦截率过高（窗口内 {blocked_count}/{total}），自动降频熔断",
                    )
                    return True
        except Exception as e:
            logger.debug(f"【发送监控】上报失败（忽略）: {e}")
        return False


# 全局单例
risk_breaker = RiskCircuitBreaker()
content_filter = SendContentFilter()
write_rate_limiter = WriteRateLimiter()
send_monitor = SendResultMonitor()
