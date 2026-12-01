"""Общий порядок записи адресов через формы, импорт и фоновые задачи."""

from collections.abc import Iterable

from sqlalchemy import text
from sqlalchemy.ext.asyncio import AsyncSession


async def lock_asset_addresses(db: AsyncSession, project_id: int, addresses: Iterable[str]) -> None:
    """Сериализует создание одного адреса в проекте, в том числе при пакетном импорте."""
    if db.bind.dialect.name == "postgresql":
        await db.execute(text(
            "SELECT pg_advisory_xact_lock(hashtextextended(:prefix || address, 0)) "
            "FROM unnest(CAST(:addresses AS text[])) AS names(address) ORDER BY address"
        ), {"prefix": f"storm-host:{project_id}:", "addresses": sorted(set(addresses))})
