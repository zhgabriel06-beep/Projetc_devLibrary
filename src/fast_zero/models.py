from datetime import datetime

from sqlalchemy import CheckConstraint, ForeignKey, func
from sqlalchemy import Enum as SQLAlchemyEnum
from sqlalchemy.orm import Mapped, mapped_column, registry, relationship

from fast_zero.enums import BookStatus

table_registry = registry()


@table_registry.mapped_as_dataclass()
class User:
    __tablename__ = 'users'

    id: Mapped[int] = mapped_column(init=False, primary_key=True)
    username: Mapped[str]
    password: Mapped[str]
    email: Mapped[str] = mapped_column(unique=True)

    created_at: Mapped[datetime] = mapped_column(
        init=False,
        server_default=func.now(),
    )

    active: Mapped[bool] = mapped_column(default=True)

    books: Mapped[list['Book']] = relationship(
        init=False,
        back_populates='user',
    )
    clean_password = None


@table_registry.mapped_as_dataclass()
class Book:
    __tablename__ = 'books'

    __table_args__ = (
        CheckConstraint(
            'rating >= 1 AND rating <= 5',
            name='rating_range',
        ),
    )

    id: Mapped[int] = mapped_column(init=False, primary_key=True)
    title: Mapped[str]
    author: Mapped[str]
    description: Mapped[str]
    rating: Mapped[int | None] = mapped_column(nullable=True)
    user_id: Mapped[int] = mapped_column(ForeignKey('users.id'))

    status: Mapped[BookStatus] = mapped_column(
        SQLAlchemyEnum(BookStatus),
        default=BookStatus.WANT_TO_READ,
    )
    user: Mapped['User'] = relationship(
        init=False,
        back_populates='books',
    )
