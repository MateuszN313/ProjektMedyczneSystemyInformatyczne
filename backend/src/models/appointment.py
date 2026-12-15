import uuid
from datetime import datetime
from decimal import Decimal

from sqlalchemy import String, DateTime, CheckConstraint, Index, ForeignKey, Numeric, text
from sqlalchemy.orm import Mapped, mapped_column, relationship

from src.db.session import Base
from src.models.documentation import MedicalRecord, VisitSummary, MedicalDocument
from src.models.form import FormSubmission
from src.models.mixin import UUIDPrimaryKeyMixin, ClinicScopedMixin, CreatedAtMixin, UpdatedAtMixin
from src.models.offer import Service
from src.models.user import User


class Appointment(UUIDPrimaryKeyMixin, ClinicScopedMixin, CreatedAtMixin, UpdatedAtMixin, Base):
    __tablename__ = "appointments"
    __table_args__ = (
        CheckConstraint("end_at > start_at", name="ck_appointment_range"),
        Index(
            "uq_appointments_active_slot",
            "doctor_id",
            "start_at",
            unique=True,
            postgresql_where=text("status = 'BOOKED'"),
        ),
        Index("ix_appointments_patient", "patient_id", "start_at"),
        Index("ix_appointments_doctor", "doctor_id", "start_at"),
    )

    patient_id: Mapped[uuid.UUID] = mapped_column(ForeignKey("users.id"))
    doctor_id: Mapped[uuid.UUID] = mapped_column(ForeignKey("users.id"))
    service_id: Mapped[uuid.UUID] = mapped_column(ForeignKey("services.id"))
    start_at: Mapped[datetime] = mapped_column(DateTime(timezone=True))
    end_at: Mapped[datetime] = mapped_column(DateTime(timezone=True))
    status: Mapped[str] = mapped_column(String(20), default="BOOKED", server_default="BOOKED")
    price_at_booking: Mapped[Decimal] = mapped_column(Numeric(10, 2))
    cancel_reason: Mapped[str | None] = mapped_column(String(500))

    patient: Mapped["User"] = relationship(foreign_keys=[patient_id])
    doctor: Mapped["User"] = relationship(foreign_keys=[doctor_id])
    service: Mapped["Service"] = relationship()
    form_submissions: Mapped[list["FormSubmission"]] = relationship(
        back_populates="appointment", passive_deletes=True
    )
    medical_record: Mapped["MedicalRecord | None"] = relationship(
        back_populates="appointment", passive_deletes=True
    )
    summary: Mapped["VisitSummary | None"] = relationship(
        back_populates="appointment", passive_deletes=True
    )
    documents: Mapped[list["MedicalDocument"]] = relationship(
        back_populates="appointment", passive_deletes=True
    )
