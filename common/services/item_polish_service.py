"""
闲鱼商品擦亮公共服务

功能：
1. 调用闲鱼 mtop.taobao.idle.item.polish 接口擦亮单个商品
2. 支持令牌过期自动重试（使用响应 Set-Cookie 更新 Cookie 后重试，最多3次）
3. 供 scheduler 定时擦亮任务与 backend-web 一键擦亮接口共用

说明：逻辑自 scheduler/app/services/scheduler/polish_task.py 抽取，
擦亮是普通 HTTP mtop 接口，仅需 Cookie+签名，不依赖 WebSocket 连接。
"""
from __future__ import annotations

import asyncio
import json
import time

import aiohttp
from loguru import logger

from common.utils.xianyu_utils import trans_cookies, generate_sign

# 擦亮 mtop API
POLISH_API = "mtop.taobao.idle.item.polish"
POLISH_URL = f"https://h5api.m.goofish.com/h5/{POLISH_API}/1.0/"

# 最大令牌过期重试次数
MAX_TOKEN_RETRY = 3


async def polish_item(cookie_str: str, item_id: str, retry_count: int = 0) -> dict:
    """擦亮商品

    支持令牌过期时存储 set-cookie 并重试（参照发货服务模式）

    Args:
        cookie_str: Cookie字符串
        item_id: 商品ID
        retry_count: 当前重试次数

    Returns:
        {"success": bool, "message": str, "cookie_str": str}
    """
    try:
        # 解析Cookie
        cookies = trans_cookies(cookie_str)

        # 获取token
        token = cookies.get('_m_h5_tk', '').split('_')[0] if cookies.get('_m_h5_tk') else ''

        if not token:
            return {"success": False, "message": "Cookie中没有找到_m_h5_tk"}

        # 生成时间戳
        t = str(int(time.time() * 1000))

        # 构造请求参数
        params = {
            'jsv': '2.7.2',
            'appKey': '34839810',
            't': t,
            'sign': '',
            'v': '2.0',
            'type': 'originaljson',
            'accountSite': 'xianyu',
            'dataType': 'json',
            'timeout': '20000',
            'api': POLISH_API,
            'sessionOption': 'AutoLoginOnly',
            'spm_cnt': 'a21ybx.item.0.0',
            'spm_pre': 'a21ybx.personal.feeds.1.42f86ac21eZ9zd',
            'log_id': '42f86ac21eZ9zd'
        }

        # 构造请求数据
        data = {
            'itemId': item_id
        }

        # 生成签名
        data_val = json.dumps(data, separators=(',', ':'))
        sign = generate_sign(params['t'], token, data_val)
        params['sign'] = sign

        # 构造请求头
        headers = {
            'accept': 'application/json',
            'accept-language': 'en,zh-CN;q=0.9,zh;q=0.8,ru;q=0.7',
            'cache-control': 'no-cache',
            'content-type': 'application/x-www-form-urlencoded',
            'pragma': 'no-cache',
            'priority': 'u=1, i',
            'sec-ch-ua': '"Google Chrome";v="141", "Not=A?Brand";v="8", "Not A(Brand";v="141"',
            'sec-ch-ua-arch': '"x64"',
            'sec-ch-ua-bitness': '"64"',
            'sec-ch-ua-mobile': '?0',
            'sec-ch-ua-platform': '"Win32"',
            'sec-ch-ua-platform-version': '"10.0.0"',
            'sec-fetch-dest': 'empty',
            'sec-fetch-mode': 'cors',
            'sec-fetch-site': 'same-site',
            'cookie': cookie_str,
            'Referer': 'https://www.goofish.com/',
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36'
        }

        # 发送请求
        async with aiohttp.ClientSession() as session:
            async with session.post(
                POLISH_URL,
                params=params,
                data={'data': data_val},
                headers=headers,
                timeout=aiohttp.ClientTimeout(total=30)
            ) as response:
                result = await response.json()

                # 打印接口返回值
                logger.info(
                    f"擦亮商品接口返回: item_id={item_id}, retry_count={retry_count}, result={result}"
                )

                # 处理响应中的set-cookie，更新cookie（令牌过期时服务端会返回新cookie）
                new_cookie_str = _handle_polish_response_cookies(response, cookie_str)

                # 判断结果
                if result.get('ret') and result['ret'][0] == 'SUCCESS::调用成功':
                    return {"success": True, "message": "擦亮成功", "cookie_str": new_cookie_str}
                else:
                    error_msg = result.get('ret', ['未知错误'])[0] if result.get('ret') else '未知错误'

                    # 如果返回"宝贝已经擦亮过了"，也视为成功
                    if '宝贝已经擦亮过了' in error_msg or 'IDLEITEM_POLISH_AGAIN' in error_msg:
                        return {"success": True, "message": "商品已经擦亮过了", "cookie_str": new_cookie_str}

                    # 令牌过期时，用更新后的cookie重试
                    ret_list = result.get('ret', [])
                    if any('TOKEN_EXOIRED' in r or 'TOKEN_EXPIRED' in r for r in ret_list):
                        if retry_count < MAX_TOKEN_RETRY - 1:
                            logger.info(
                                f"商品 {item_id} 擦亮令牌过期，"
                                f"已更新Cookie，准备重试({retry_count + 1}/{MAX_TOKEN_RETRY - 1})"
                            )
                            await asyncio.sleep(0.5)
                            return await polish_item(new_cookie_str, item_id, retry_count + 1)

                    return {"success": False, "message": error_msg, "cookie_str": new_cookie_str}

    except aiohttp.ClientError as e:
        return {"success": False, "message": f"商品 {item_id} 网络请求失败: {e}"}
    except Exception as e:
        return {"success": False, "message": f"商品 {item_id} 擦亮异常: {e}"}


def _handle_polish_response_cookies(response, original_cookie_str: str) -> str:
    """处理擦亮API响应中的set-cookie，返回更新后的cookie字符串

    令牌过期时服务端会在响应头中返回新的cookie（包含新的_m_h5_tk），
    存储后重试请求即可使用新的token签名

    Args:
        response: HTTP响应对象
        original_cookie_str: 原始Cookie字符串

    Returns:
        更新后的Cookie字符串
    """
    try:
        if 'set-cookie' in response.headers:
            new_cookies = {}
            for cookie in response.headers.getall('set-cookie', []):
                if '=' in cookie:
                    name, value = cookie.split(';')[0].split('=', 1)
                    new_cookies[name.strip()] = value.strip()

            if new_cookies:
                existing_cookies = trans_cookies(original_cookie_str)
                existing_cookies.update(new_cookies)
                updated_str = '; '.join([f"{k}={v}" for k, v in existing_cookies.items()])
                logger.info(f"已从擦亮响应中更新Cookie（含{len(new_cookies)}个字段）")
                return updated_str
    except Exception as e:
        logger.warning(f"处理擦亮响应Cookie失败: {e}")

    return original_cookie_str
