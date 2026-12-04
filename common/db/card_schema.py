"""卡券表结构自检，由 init_database 统一调用，幂等补齐缺失字段。

说明:
    卡券类型持续扩展（api / script 等）时会有新增列需求，本模块用「遍历 ORM 全部列」
    的方式补齐，后续再加字段无需改动这里；同时保留卡券安全相关结构变更（软删除字段），
    只做幂等补齐，不删除或修复历史业务数据。
"""
from __future__ import annotations

from loguru import logger
from sqlalchemy import text
from sqlalchemy.ext.asyncio import AsyncConnection
from sqlalchemy.schema import CreateColumn

from common.models.card import Card


_CARD_SOFT_DELETE_DDL = {
    "xy_cards": "ALTER TABLE xy_cards ADD COLUMN is_deleted TINYINT(1) NOT NULL DEFAULT 0 COMMENT '是否已软删除'",
    "xy_card_item_relations": "ALTER TABLE xy_card_item_relations ADD COLUMN is_deleted TINYINT(1) NOT NULL DEFAULT 0 COMMENT '是否已软删除'",
}


async def ensure_card_schema(conn: AsyncConnection) -> None:
    """补齐卡券表缺失字段（含 script_config）与软删除字段。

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

    # 卡券安全相关结构变更：幂等补齐软删除字段（若 ORM 已补齐则直接跳过）。
    for table_name, ddl in _CARD_SOFT_DELETE_DDL.items():
        result = await conn.execute(text(
            "SELECT COUNT(*) FROM information_schema.COLUMNS "
            "WHERE TABLE_SCHEMA=DATABASE() AND TABLE_NAME=:table_name AND COLUMN_NAME=:column_name"
        ), {"table_name": table_name, "column_name": "is_deleted"})
        if result.scalar():
            logger.info("卡券软删除字段已存在: table={}", table_name)
            continue
        try:
            await conn.execute(text(ddl))
        except Exception:
            logger.exception("卡券软删除字段补齐失败，禁止继续启动: table={}", table_name)
            raise
        logger.info("卡券软删除字段补齐成功: table={}", table_name)

    logger.info("卡券表结构自检完成")
