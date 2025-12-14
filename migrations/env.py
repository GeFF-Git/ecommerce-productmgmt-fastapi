import asyncio
from logging.config import fileConfig

from sqlalchemy import pool
from sqlalchemy.engine import Connection
from sqlalchemy.ext.asyncio import async_engine_from_config

from alembic import context

# Import your models here so Alembic can see them
from src.app.infrastructure.db.base import Base
from src.app.infrastructure.db.models.product import Product, ProductAttribute
from src.app.infrastructure.db.models.category import Category, CategoryAttribute, AttributeDataType
from src.app.core.config import settings

config = context.config

# Use sync URL for Alembic migrations (offline mode)
# For online mode, we'll convert to async
sync_database_url = settings.DATABASE_URL_SYNC
config.set_main_option("sqlalchemy.url", sync_database_url)

if config.config_file_name is not None:
    fileConfig(config.config_file_name)

target_metadata = Base.metadata

def run_migrations_offline() -> None:
    url = config.get_main_option("sqlalchemy.url")
    context.configure(
        url=url,
        target_metadata=target_metadata,
        literal_binds=True,
        dialect_opts={"paramstyle": "named"},
    )

    with context.begin_transaction():
        context.run_migrations()

def do_run_migrations(connection: Connection) -> None:
    context.configure(connection=connection, target_metadata=target_metadata)

    with context.begin_transaction():
        context.run_migrations()

async def run_migrations_online() -> None:
    # For async migrations, use aioodbc driver
    from sqlalchemy.ext.asyncio import create_async_engine
    connectable = create_async_engine(
        settings.SQLALCHEMY_DATABASE_URI,  # This uses aioodbc
        poolclass=pool.NullPool,
    )

    async with connectable.connect() as connection:
        await connection.run_sync(do_run_migrations)

    await connectable.dispose()

if context.is_offline_mode():
    run_migrations_offline()
else:
    asyncio.run(run_migrations_online())