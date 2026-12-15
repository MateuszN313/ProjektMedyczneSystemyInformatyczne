import uuid
from datetime import datetime

from sqlalchemy import String, DateTime, ForeignKey, text, Index, CheckConstraint, Enum, false, UniqueConstraint
from sqlalchemy.orm import Mapped, mapped_column, relationship

from src.db.session import Base
from src.models.appointment import Appointment
from src.models.enums import FieldType
from src.models.mixin import UUIDPrimaryKeyMixin, ClinicScopedMixin, CreatedAtMixin
from src.models.offer import Specialty, Service
from src.models.user import User


class VisitForm(UUIDPrimaryKeyMixin, ClinicScopedMixin, CreatedAtMixin, Base):
    __tablename__ = "visit_forms"

    series_id: Mapped[uuid.UUID]
    previous_version_id: Mapped[uuid.UUID | None] = mapped_column(ForeignKey("visit_forms.id"))
    name: Mapped[str] = mapped_column(String(150))
    description: Mapped[str | None] = mapped_column(String(500))
    status: Mapped[str] = mapped_column(String(16), default="DRAFT", server_default="DRAFT")
    version: Mapped[int] = mapped_column(default=1, server_default=text("1"))
    published_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True))
    created_by: Mapped[uuid.UUID] = mapped_column(ForeignKey("users.id"))

    previous_version: Mapped["VisitForm | None"] = relationship(remote_side="VisitForm.id")
    creator: Mapped["User"] = relationship()
    fields: Mapped[list["FormField"]] = relationship(
        back_populates="form",
        cascade="all, delete-orphan",
        passive_deletes=True,
        order_by="FormField.position",
    )
    assignments: Mapped[list["FormAssignment"]] = relationship(
        back_populates="form", cascade="all, delete-orphan", passive_deletes=True
    )


Index(
    "ix_visit_forms_clinic",
    VisitForm.clinic_id,
    VisitForm.status,
    VisitForm.created_at.desc(),
)


class FormField(UUIDPrimaryKeyMixin, Base):
    __tablename__ = "form_fields"
    __table_args__ = (
        CheckConstraint(
            "field_type IN ('TEXT', 'CHOICE', 'YES_NO', 'DATE')", name="ck_form_field_type"
        ),
        Index("uq_form_field_name", "form_id", "name", unique=True),
    )

    form_id: Mapped[uuid.UUID] = mapped_column(
        ForeignKey("visit_forms.id", ondelete="CASCADE")
    )
    name: Mapped[str] = mapped_column(String(64))
    label: Mapped[str] = mapped_column(String(200))
    field_type: Mapped[FieldType] = mapped_column(
        Enum(FieldType, native_enum=False, length=16)
    )
    required: Mapped[bool] = mapped_column(default=False, server_default=false())
    options: Mapped[str | None] = mapped_column(String(1000))
    position: Mapped[int]

    form: Mapped["VisitForm"] = relationship(back_populates="fields")


class FormAssignment(UUIDPrimaryKeyMixin, Base):
    __tablename__ = "form_assignments"
    __table_args__ = (
        CheckConstraint(
            "(service_id IS NULL AND specialty_id IS NOT NULL) "
            "OR (service_id IS NOT NULL AND specialty_id IS NULL)",
            name="ck_form_assignment_target",
        ),
        Index("ix_form_assignments_form", "form_id"),
    )

    form_id: Mapped[uuid.UUID] = mapped_column(
        ForeignKey("visit_forms.id", ondelete="CASCADE")
    )
    service_id: Mapped[uuid.UUID | None] = mapped_column(ForeignKey("services.id"))
    specialty_id: Mapped[uuid.UUID | None] = mapped_column(ForeignKey("specialties.id"))

    form: Mapped["VisitForm"] = relationship(back_populates="assignments")
    service: Mapped["Service | None"] = relationship()
    specialty: Mapped["Specialty | None"] = relationship()


class FormSubmission(UUIDPrimaryKeyMixin, ClinicScopedMixin, CreatedAtMixin, Base):
    __tablename__ = "form_submissions"
    __table_args__ = (
        UniqueConstraint("form_id", "appointment_id", name="uq_form_submission"),
        Index("ix_form_submissions_appointment", "appointment_id"),
    )

    form_id: Mapped[uuid.UUID] = mapped_column(ForeignKey("visit_forms.id"))
    appointment_id: Mapped[uuid.UUID] = mapped_column(
        ForeignKey("appointments.id", ondelete="CASCADE")
    )
    patient_id: Mapped[uuid.UUID] = mapped_column(ForeignKey("users.id"))
    status: Mapped[str] = mapped_column(String(16), default="DRAFT", server_default="DRAFT")
    submitted_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True))

    form: Mapped["VisitForm"] = relationship()
    appointment: Mapped["Appointment"] = relationship(back_populates="form_submissions")
    patient: Mapped["User"] = relationship()
    answers: Mapped[list["FormAnswer"]] = relationship(
        back_populates="submission", cascade="all, delete-orphan", passive_deletes=True
    )


Index(
    "ix_form_submissions_patient",
    FormSubmission.patient_id,
    FormSubmission.created_at.desc(),
)


class FormAnswer(UUIDPrimaryKeyMixin, UpdatedAtMixin, Base):
    __tablename__ = "form_answers"
    __table_args__ = (UniqueConstraint("submission_id", "field_id", name="uq_form_answer"),)

    submission_id: Mapped[uuid.UUID] = mapped_column(
        ForeignKey("form_submissions.id", ondelete="CASCADE")
    )
    field_id: Mapped[uuid.UUID] = mapped_column(ForeignKey("form_fields.id"))
    value: Mapped[str | None] = mapped_column(String(2000))

    submission: Mapped["FormSubmission"] = relationship(back_populates="answers")
    field: Mapped["FormField"] = relationship()
