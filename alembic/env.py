import asyncio
import os
from logging.config import fileConfig
from typing import Any

from sqlalchemy import pool
from sqlalchemy.engine import Connection
from sqlalchemy.ext.asyncio import async_engine_from_config

from alembic import context  # type: ignore
from app.db.connection import DATABASE_URL
from app.models.Base import Base
from app.models.Project import Project  # noqa: F401
from app.models.Ticket import Ticket  # noqa: F401
from app.models.User import User  # noqa: F401
from app.models.Workspace import Workspace, WorkspaceMember  # noqa: F401

config = context.config
section = config.config_ini_section
config.set_section_option(section, "DATABASE_URL", DATABASE_URL)

if config.config_file_name is not None:
    fileConfig(config.config_file_name)

target_metadata = Base.metadata
VERSIONS_DIR = os.path.join(os.path.dirname(__file__), "versions")


def _next_revision_id() -> str:
    existing = [
        int(f.split("_")[0])
        for f in os.listdir(VERSIONS_DIR)
        if f.endswith(".py") and f[0:4].isdigit()
    ]
    next_num = max(existing, default=0) + 1
    return f"{next_num:04d}"


def process_revision_directives(
    context: Any, revision: Any, directives: list[Any]
) -> None:
    if directives:
        script = directives[0]
        script.rev_id = _next_revision_id()


def run_migrations_offline() -> None:
    url = config.get_main_option("sqlalchemy.url")
    context.configure(
        url=url,
        target_metadata=target_metadata,
        literal_binds=True,
        dialect_opts={"paramstyle": "named"},
        process_revision_directives=process_revision_directives,
    )
    with context.begin_transaction():
        context.run_migrations()


def do_run_migrations(connection: Connection) -> None:
    context.configure(
        connection=connection,
        target_metadata=target_metadata,
        process_revision_directives=process_revision_directives,
    )
    with context.begin_transaction():
        context.run_migrations()


async def run_async_migrations() -> None:
    connectable = async_engine_from_config(
        config.get_section(config.config_ini_section, {}),
        prefix="sqlalchemy.",
        poolclass=pool.NullPool,
    )
    async with connectable.connect() as connection:
        await connection.run_sync(do_run_migrations)
    await connectable.dispose()


def run_migrations_online() -> None:
    asyncio.run(run_async_migrations())


if context.is_offline_mode():
    run_migrations_offline()
else:
    run_migrations_online()
