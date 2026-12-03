"""卡券表结构自检，由 init_database 统一调用，幂等补齐缺失字段。

说明:
    卡券类型持续扩展（api / script 等）时会有新增列需求，本模块用「遍历 ORM 全部列」
    的方式补齐，后续再加字段无需改动这里。
"""
from __future__ import annotations

from loguru import logger
from sqlalchemy import text
from sqlalchemy.ext.asyncio import AsyncConnection
from sqlalchemy.schema import CreateColumn

from common.models.card import Card


async def ensure_card_schema(conn: AsyncConnection) -> None:
    """补齐卡券表缺失字段（当前用于 script_config）。

    Args:
        conn: 统一初始化入口提供的、持有初始化锁的数据库连接。
    Returns:
        无返回值，失败向初始化入口抛出异常并阻止带病启动。
    """
    table = Card.__table__
    await conn.run_sync(lambda sync_conn: table.create(sync_conn, checkfirst=True))

    columns = set((await conn.execute(text(
        "SELECT COLUMN_NAME FROM information_schema.COLUMNS "
        "WHERE TABLE_SCHEMA = DATABASE() AND TABLE_NAME = :table_name"
    ), {"table_name": table.name})).scalars())
    for column in table.columns:
        if column.name not in columns:
            # 标识符和 DDL 来自固定 ORM 定义，业务输入不参与构建 SQL。
            definition = str(CreateColumn(column).compile(dialect=conn.dialect))
            if column.primary_key:
                definition += " PRIMARY KEY"
            await conn.execute(text(f"ALTER TABLE `{table.name}` ADD COLUMN {definition}"))
            logger.info("卡券字段已补齐: {}.{}", table.name, column.name)

    logger.info("卡券表结构自检完成")
