import uuid
from datetime import datetime, timezone

from sqlalchemy import DateTime, ForeignKey
from sqlalchemy.orm import Mapped, mapped_column, relationship, declared_attr

from src.models.user import User


def utcnow() -> datetime:
    return datetime.now(timezone.utc)

class UUIDPrimaryKeyMixin:
    id: Mapped[uuid.UUID] = mapped_column(primary_key=True, default=uuid.uuid4, sort_order=-10)

class CreatedAtMixin:
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), default=utcnow, sort_order=10
    )

class UpdatedAtMixin:
    updated_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), default=utcnow, onupdate=utcnow, sort_order=11
    )

class ClinicScopedMixin:
    clinic_id: Mapped[uuid.UUID] = mapped_column(
        ForeignKey("clinics.id", ondelete="CASCADE"), sort_order=-9
    )

class VisitLinkedMixin:
    appointment_id: Mapped[uuid.UUID] = mapped_column(
        ForeignKey("appointments.id", ondelete="CASCADE"), sort_order=-8
    )
    patient_id: Mapped[uuid.UUID] = mapped_column(ForeignKey("users.id"), sort_order=-7)
    doctor_id: Mapped[uuid.UUID] = mapped_column(ForeignKey("users.id"), sort_order=-6)

    @declared_attr
    def patient(cls) -> Mapped["User"]:
        return relationship("User", foreign_keys=lambda: [cls.patient_id])

    @declared_attr
    def doctor(cls) -> Mapped["User"]:
        return relationship("User", foreign_keys=lambda: [cls.doctor_id])