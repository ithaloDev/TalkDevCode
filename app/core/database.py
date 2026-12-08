from sqlalchemy import event, make_url
from sqlalchemy.ext.asyncio import AsyncAttrs
from sqlalchemy.orm import DeclarativeBase
from app.core.config import settings
from sqlalchemy.ext.asyncio import create_async_engine, async_sessionmaker

class Base(DeclarativeBase):
    pass

database_url = make_url(settings.SQLALCHEMY_DATABASE_URL)

connect_args = {}

_is_sqlite = database_url.drivername.startswith("sqlite")

if _is_sqlite:
    connect_args["check_same_thread"] = False
    
engine = create_async_engine(
    database_url,
    connect_args=connect_args,
    echo=settings.SQL_ECHO,
    pool_pre_ping=True,
)


SessionFactory = async_sessionmaker(
    bind=engine,
    autoflush=False,
    expire_on_commit=False
)
    
if _is_sqlite:
    @event.listens_for(engine.sync_engine, "connect")
    def configure_sqlite(dbapi_connection, _connection_record):
        cursor = dbapi_connection.cursor()
        cursor.execute("PRAGMA foreign_keys=ON")
        cursor.execute("PRAGMA journal_mode=WAL")
        cursor.execute("PRAGMA busy_timeout=5000")
        cursor.close()