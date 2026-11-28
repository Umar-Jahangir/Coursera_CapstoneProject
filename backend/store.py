from contextlib import contextmanager
from datetime import datetime, timezone

from sqlalchemy import Integer, String, Text, create_engine, text
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column, sessionmaker


def now():
    return datetime.now(timezone.utc).isoformat(timespec="microseconds")


class AccountSchema(DeclarativeBase):
    pass


class AuditSchema(DeclarativeBase):
    pass


class Account(AccountSchema):
    __tablename__ = "accounts"
    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(100))
    email: Mapped[str] = mapped_column(String(254), unique=True)
    company: Mapped[str] = mapped_column(String(120))
    status: Mapped[str] = mapped_column(String(12), index=True)
    created_at: Mapped[str] = mapped_column(String(32))
    updated_at: Mapped[str] = mapped_column(String(32))

    def view(self):
        return {column.name: getattr(self, column.name) for column in self.__table__.columns}


class Outbox(AccountSchema):
    __tablename__ = "outbox"
    id: Mapped[str] = mapped_column(String(36), primary_key=True)
    payload: Mapped[str] = mapped_column(Text)
    queued_at: Mapped[str] = mapped_column(String(32), index=True)


class Event(AuditSchema):
    __tablename__ = "events"
    id: Mapped[str] = mapped_column(String(36), primary_key=True)
    account_id: Mapped[int] = mapped_column(Integer, index=True)
    action: Mapped[str] = mapped_column(String(20))
    name: Mapped[str] = mapped_column(String(100))
    occurred_at: Mapped[str] = mapped_column(String(32), index=True)

    def view(self):
        return {column.name: getattr(self, column.name) for column in self.__table__.columns}


class Store:
    def __init__(self, url):
        self.engine = create_engine(url, pool_pre_ping=True)
        self.session = sessionmaker(self.engine, expire_on_commit=False)

    def migrate(self, schema):
        with self.engine.begin() as connection:
            connection.execute(text("CREATE TABLE IF NOT EXISTS schema_version (version INTEGER PRIMARY KEY)"))
            version = connection.execute(text("SELECT MAX(version) FROM schema_version")).scalar_one()
            if version is None:
                schema.metadata.create_all(connection)
                connection.execute(text("INSERT INTO schema_version (version) VALUES (1)"))
            elif version != 1:
                raise RuntimeError(f"Unsupported schema version: {version}")

    @contextmanager
    def transaction(self):
        with self.session.begin() as session:
            yield session

    def ready(self):
        with self.engine.connect() as connection:
            return connection.execute(text("SELECT 1")).scalar_one() == 1
