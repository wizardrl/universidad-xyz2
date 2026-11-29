import uuid

from sqlalchemy import CheckConstraint, Integer, String
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import Mapped, mapped_column

from app.database.base import Base


class Course(Base):
    __tablename__ = "courses"

    __table_args__ = (
        CheckConstraint(
            "creditos > 0",
            name="ck_courses_creditos_positive"
        ),
    )

    id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True),
        primary_key=True,
        default=uuid.uuid4
    )

    codigo: Mapped[str] = mapped_column(
        String(20),
        unique=True,
        nullable=False,
        index=True
    )

    nombre: Mapped[str] = mapped_column(
        String(120),
        nullable=False
    )

    creditos: Mapped[int] = mapped_column(
        Integer,
        nullable=False
    )

    docente: Mapped[str] = mapped_column(
        String(120),
        nullable=False
    )