from datetime import datetime

from sqlalchemy import String, DateTime, Enum, Index, true, text, func, CheckConstraint, false
from sqlalchemy.orm import Mapped, mapped_column, relationship

from src.db.session import Base
from src.models.clinic import Clinic
from src.models.enums import UserRole
from src.models.mixin import UUIDPrimaryKeyMixin, ClinicScopedMixin, CreatedAtMixin
from src.models.offer import Specialty, Service


class User(UUIDPrimaryKeyMixin, ClinicScopedMixin, CreatedAtMixin, Base):
    __tablename__ = "users"
    __table_args__ = (
        CheckConstraint("role IN ('PATIENT', 'DOCTOR', 'CLINIC_ADMIN')", name="users_role_check"),
    )

    role: Mapped[UserRole] = mapped_column(
        Enum(UserRole, native_enum=False, length=20)
    )
    email: Mapped[str] = mapped_column(String(255))
    login: Mapped[str] = mapped_column(String(100))
    password_hash: Mapped[str] = mapped_column(String(255))
    first_name: Mapped[str | None] = mapped_column(String(100))
    last_name: Mapped[str | None] = mapped_column(String(150))
    pesel: Mapped[str | None] = mapped_column(String(11))
    phone: Mapped[str | None] = mapped_column(String(50))
    active: Mapped[bool] = mapped_column(default=False, server_default=false())
    rodo_accepted: Mapped[bool] = mapped_column(default=False, server_default=false())
    rodo_accepted_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True))
    must_change_password: Mapped[bool] = mapped_column(default=False, server_default=false())
    failed_attempts: Mapped[int] = mapped_column(default=0, server_default=text("0"))
    locked_until: Mapped[datetime | None] = mapped_column(DateTime(timezone=True))
    pwz: Mapped[str | None] = mapped_column(String(20))
    anonymized_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True))

    clinic: Mapped["Clinic"] = relationship(back_populates="users")
    specialties: Mapped[list["Specialty"]] = relationship(
        secondary="doctor_specialties", back_populates="doctors", passive_deletes=True
    )
    services: Mapped[list["Service"]] = relationship(
        secondary="doctor_services", back_populates="doctors", passive_deletes=True
    )


Index("uq_users_email_per_clinic", User.clinic_id, func.lower(User.email), unique=True)
Index("uq_users_login_per_clinic", User.clinic_id, func.lower(User.login), unique=True)
Index(
    "uq_users_pesel_per_clinic",
    User.clinic_id,
    User.pesel,
    unique=True,
    postgresql_where=User.pesel.is_not(None),
)
Index("uq_users_pwz", User.pwz, unique=True, postgresql_where=User.pwz.is_not(None))
Index(
    "ix_users_anonymized_at",
    User.anonymized_at,
    postgresql_where=User.anonymized_at.is_not(None),
)


class PlatformAdmin(UUIDPrimaryKeyMixin, CreatedAtMixin, Base):
    __tablename__ = "platform_admins"

    email: Mapped[str] = mapped_column(String(255))
    login: Mapped[str] = mapped_column(String(100))
    password_hash: Mapped[str] = mapped_column(String(255))
    active: Mapped[bool] = mapped_column(default=True, server_default=true())
    failed_attempts: Mapped[int] = mapped_column(default=0, server_default=text("0"))
    locked_until: Mapped[datetime | None] = mapped_column(DateTime(timezone=True))


Index("uq_platform_admins_email", func.lower(PlatformAdmin.email), unique=True)
Index("uq_platform_admins_login", func.lower(PlatformAdmin.login), unique=True)
