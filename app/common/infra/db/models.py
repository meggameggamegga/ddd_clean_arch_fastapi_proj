from datetime import timezone, datetime

from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column


def datetime_now() -> datetime:
    return datetime.now(tz=timezone.utc).replace(tzinfo=None, microsecond=0)


class Base(DeclarativeBase):
    __abstract__ = True


class TimestampMixin:
    """
    Mixin for adding timestamp fields.

    Attributes:
        created_at: The creation timestamp.
        updated_at: The update timestamp.
    """

    created_at: Mapped[datetime] = mapped_column(default=datetime_now, nullable=False)
    updated_at: Mapped[datetime] = mapped_column(
        default=datetime_now,
        onupdate=datetime_now,
        nullable=False,
    )
