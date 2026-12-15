import uuid
from decimal import Decimal

from sqlalchemy import Column, ForeignKey, Index, Numeric, String, Table, func, true
from sqlalchemy.orm import Mapped, mapped_column, relationship

from src.db.session import Base
from src.models.clinic import Clinic
from src.models.mixin import UUIDPrimaryKeyMixin, ClinicScopedMixin, CreatedAtMixin
from src.models.user import User

doctor_specialties = Table(
    "doctor_specialties",
    Base.metadata,
    Column("user_id", ForeignKey("users.id", ondelete="CASCADE"), primary_key=True),
    Column("specialty_id", ForeignKey("specialties.id", ondelete="CASCADE"), primary_key=True),
)

doctor_services = Table(
    "doctor_services",
    Base.metadata,
    Column("user_id", ForeignKey("users.id", ondelete="CASCADE"), primary_key=True),
    Column("service_id", ForeignKey("services.id", ondelete="CASCADE"), primary_key=True),
)


class Specialty(UUIDPrimaryKeyMixin, ClinicScopedMixin, CreatedAtMixin, Base):
    __tablename__ = "specialties"

    name: Mapped[str] = mapped_column(String(150))
    description: Mapped[str | None] = mapped_column(String(500))
    active: Mapped[bool] = mapped_column(default=True, server_default=true())

    clinic: Mapped["Clinic"] = relationship(back_populates="specialties")
    services: Mapped[list["Service"]] = relationship(
        back_populates="specialty", passive_deletes=True
    )
    doctors: Mapped[list["User"]] = relationship(
        secondary=doctor_specialties, back_populates="specialties", passive_deletes=True
    )


Index("uq_specialties_name", Specialty.clinic_id, func.lower(Specialty.name), unique=True)


class Service(UUIDPrimaryKeyMixin, ClinicScopedMixin, CreatedAtMixin, Base):
    __tablename__ = "services"

    specialty_id: Mapped[uuid.UUID | None] = mapped_column(
        ForeignKey("specialties.id", ondelete="SET NULL")
    )
    name: Mapped[str] = mapped_column(String(150))
    description: Mapped[str | None] = mapped_column(String(500))
    price: Mapped[Decimal] = mapped_column(Numeric(10, 2))
    duration_minutes: Mapped[int]
    active: Mapped[bool] = mapped_column(default=True, server_default=true())

    clinic: Mapped["Clinic"] = relationship(back_populates="services")
    specialty: Mapped["Specialty | None"] = relationship(back_populates="services")
    doctors: Mapped[list["User"]] = relationship(
        secondary=doctor_services, back_populates="services", passive_deletes=True
    )


Index("uq_services_name", Service.clinic_id, func.lower(Service.name), unique=True)
