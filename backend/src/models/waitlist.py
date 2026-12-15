import uuid
from datetime import date, datetime

from sqlalchemy import CheckConstraint, DateTime, ForeignKey, Index, String
from sqlalchemy.orm import Mapped, mapped_column, relationship

from src.db.session import Base
from src.models.appointment import Appointment
from src.models.mixin import UUIDPrimaryKeyMixin, ClinicScopedMixin, CreatedAtMixin
from src.models.offer import Service, Specialty
from src.models.user import User


class WaitingListEntry(UUIDPrimaryKeyMixin, ClinicScopedMixin, CreatedAtMixin, Base):
    __tablename__ = "waiting_list_entries"
    __table_args__ = (
        CheckConstraint("date_to >= date_from", name="ck_waitlist_range"),
        Index("ix_waitlist_clinic", "clinic_id", "status", "created_at"),
    )

    patient_id: Mapped[uuid.UUID] = mapped_column(ForeignKey("users.id"))
    service_id: Mapped[uuid.UUID | None] = mapped_column(ForeignKey("services.id"))
    specialty_id: Mapped[uuid.UUID | None] = mapped_column(ForeignKey("specialties.id"))
    doctor_id: Mapped[uuid.UUID | None] = mapped_column(ForeignKey("users.id"))
    date_from: Mapped[date]
    date_to: Mapped[date]
    preferred_times: Mapped[str | None] = mapped_column(String(100))
    channels: Mapped[str | None] = mapped_column(String(100))
    linked_appointment_id: Mapped[uuid.UUID | None] = mapped_column(
        ForeignKey("appointments.id")
    )
    status: Mapped[str] = mapped_column(String(20), default="ACTIVE", server_default="ACTIVE")

    patient: Mapped["User"] = relationship(foreign_keys=[patient_id])
    doctor: Mapped["User | None"] = relationship(foreign_keys=[doctor_id])
    service: Mapped["Service | None"] = relationship()
    specialty: Mapped["Specialty | None"] = relationship()
    linked_appointment: Mapped["Appointment | None"] = relationship()
    offers: Mapped[list["WaitlistOffer"]] = relationship(
        back_populates="entry", cascade="all, delete-orphan", passive_deletes=True
    )


class WaitlistOffer(UUIDPrimaryKeyMixin, ClinicScopedMixin, CreatedAtMixin, Base):
    __tablename__ = "waitlist_offers"
    __table_args__ = (Index("ix_waitlist_offers_patient", "patient_id", "status"),)

    entry_id: Mapped[uuid.UUID] = mapped_column(
        ForeignKey("waiting_list_entries.id", ondelete="CASCADE")
    )
    patient_id: Mapped[uuid.UUID] = mapped_column(ForeignKey("users.id"))
    doctor_id: Mapped[uuid.UUID] = mapped_column(ForeignKey("users.id"))
    service_id: Mapped[uuid.UUID] = mapped_column(ForeignKey("services.id"))
    slot_start: Mapped[datetime] = mapped_column(DateTime(timezone=True))
    slot_end: Mapped[datetime] = mapped_column(DateTime(timezone=True))
    hold_expires_at: Mapped[datetime] = mapped_column(DateTime(timezone=True))
    status: Mapped[str] = mapped_column(String(20), default="PENDING", server_default="PENDING")

    entry: Mapped["WaitingListEntry"] = relationship(back_populates="offers")
    patient: Mapped["User"] = relationship(foreign_keys=[patient_id])
    doctor: Mapped["User"] = relationship(foreign_keys=[doctor_id])
    service: Mapped["Service"] = relationship()
