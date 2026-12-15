import uuid

from sqlalchemy import String, ForeignKey, UniqueConstraint, Index, CheckConstraint, Enum
from sqlalchemy.orm import Mapped, mapped_column, relationship, declared_attr

from src.db.session import Base
from src.models.appointment import Appointment
from src.models.enums import DocumentKind
from src.models.mixin import UUIDPrimaryKeyMixin, ClinicScopedMixin, VisitLinkedMixin,CreatedAtMixin, UpdatedAtMixin


class MedicalRecord(UUIDPrimaryKeyMixin, ClinicScopedMixin, VisitLinkedMixin, CreatedAtMixin, UpdatedAtMixin, Base):
    __tablename__ = "medical_records"
    __table_args__ = (
        UniqueConstraint("appointment_id", name="uq_medical_record_appointment"),
    )

    history: Mapped[str | None] = mapped_column(String(4000))
    examination: Mapped[str | None] = mapped_column(String(4000))
    diagnosis_code: Mapped[str | None] = mapped_column(String(20))
    diagnosis_note: Mapped[str | None] = mapped_column(String(500))
    status: Mapped[str] = mapped_column(String(16), default="DRAFT", server_default="DRAFT")

    appointment: Mapped["Appointment"] = relationship(back_populates="medical_record")


Index(
    "ix_medical_records_patient",
    MedicalRecord.patient_id,
    MedicalRecord.created_at.desc(),
)


class VisitSummary(
    UUIDPrimaryKeyMixin,
    ClinicScopedMixin,
    VisitLinkedMixin,
    CreatedAtMixin,
    UpdatedAtMixin,
    Base,
):
    __tablename__ = "visit_summaries"
    __table_args__ = (
        UniqueConstraint("appointment_id", name="uq_visit_summary_appointment"),
    )

    recommendations: Mapped[str] = mapped_column(String(4000))
    internal_note: Mapped[str | None] = mapped_column(String(4000))
    follow_up_note: Mapped[str | None] = mapped_column(String(500))

    appointment: Mapped["Appointment"] = relationship(back_populates="summary")


class MedicalDocument(
    UUIDPrimaryKeyMixin, ClinicScopedMixin, VisitLinkedMixin, CreatedAtMixin, Base
):
    __tablename__ = "medical_documents"
    __table_args__ = (
        CheckConstraint("kind IN ('PRESCRIPTION', 'REFERRAL')", name="medical_documents_kind_check"),
    )

    kind: Mapped[DocumentKind] = mapped_column(
        Enum(DocumentKind, native_enum=False, length=16)
    )
    code: Mapped[str] = mapped_column(String(64), unique=True)
    payload: Mapped[str] = mapped_column(String(4000))

    appointment: Mapped["Appointment"] = relationship(back_populates="documents")


Index(
    "ix_medical_documents_patient",
    MedicalDocument.patient_id,
    MedicalDocument.created_at.desc(),
)
