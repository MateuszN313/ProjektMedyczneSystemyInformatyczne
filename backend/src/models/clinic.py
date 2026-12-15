from datetime import datetime

from sqlalchemy import String, Index, DateTime, true, text, func
from sqlalchemy.orm import Mapped, mapped_column, relationship

from src.db.session import Base
from src.models.mixin import UUIDPrimaryKeyMixin, CreatedAtMixin
from src.models.offer import Specialty, Service
from src.models.user import User


class Clinic(UUIDPrimaryKeyMixin, CreatedAtMixin, Base):
    __tablename__ = "clinics"

    slug: Mapped[str] = mapped_column(String(100), unique=True)
    name: Mapped[str] = mapped_column(String(200))
    nip: Mapped[str | None] = mapped_column(String(10), unique=True)
    email: Mapped[str | None] = mapped_column(String(255))
    phone: Mapped[str | None] = mapped_column(String(50))
    address: Mapped[str | None] = mapped_column(String(500))
    active: Mapped[bool] = mapped_column(default=True, server_default=true())
    plan: Mapped[str] = mapped_column(String(30), default="BASIC", server_default="BASIC")
    doctor_limit: Mapped[int] = mapped_column(default=10, server_default=text("10"))
    archived_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True))

    users: Mapped[list["User"]] = relationship(back_populates="clinic", passive_deletes=True)
    specialties: Mapped[list["Specialty"]] = relationship(
        back_populates="clinic", passive_deletes=True
    )
    services: Mapped[list["Service"]] = relationship(
        back_populates="clinic", passive_deletes=True
    )


Index(
    "uq_clinics_email",
    func.lower(Clinic.email),
    unique=True,
    postgresql_where=Clinic.email.is_not(None),
)