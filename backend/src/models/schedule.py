import uuid
from datetime import date, datetime, time

from sqlalchemy import CheckConstraint, DateTime, ForeignKey, Index, String, true
from sqlalchemy.orm import Mapped, mapped_column, relationship

from src.db.session import Base
from src.models.mixin import UUIDPrimaryKeyMixin, ClinicScopedMixin, CreatedAtMixin
from src.models.user import User


class ScheduleBlock(UUIDPrimaryKeyMixin, ClinicScopedMixin, CreatedAtMixin, Base):
    __tablename__ = "schedule_blocks"
    __table_args__ = (
        CheckConstraint("weekday BETWEEN 1 AND 7", name="schedule_blocks_weekday_check"),
        CheckConstraint("end_time > start_time", name="ck_schedule_block_order"),
    )

    doctor_id: Mapped[uuid.UUID] = mapped_column(ForeignKey("users.id", ondelete="CASCADE"))
    weekday: Mapped[int]
    start_time: Mapped[time]
    end_time: Mapped[time]
    active: Mapped[bool] = mapped_column(default=True, server_default=true())

    doctor: Mapped["User"] = relationship()


Index(
    "ix_schedule_blocks_doctor",
    ScheduleBlock.doctor_id,
    ScheduleBlock.weekday,
    postgresql_where=ScheduleBlock.active,
)


class Absence(UUIDPrimaryKeyMixin, ClinicScopedMixin, CreatedAtMixin, Base):
    __tablename__ = "absences"
    __table_args__ = (
        CheckConstraint("date_to >= date_from", name="ck_absence_range"),
        Index("ix_absences_doctor", "doctor_id", "date_from", "date_to"),
    )

    doctor_id: Mapped[uuid.UUID] = mapped_column(ForeignKey("users.id", ondelete="CASCADE"))
    date_from: Mapped[date]
    date_to: Mapped[date]
    reason: Mapped[str] = mapped_column(String(20))
    note: Mapped[str | None] = mapped_column(String(500))
    status: Mapped[str] = mapped_column(String(20), default="PENDING", server_default="PENDING")
    created_by: Mapped[uuid.UUID] = mapped_column(ForeignKey("users.id"))
    handled_by: Mapped[uuid.UUID | None] = mapped_column(ForeignKey("users.id"))
    handled_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True))

    doctor: Mapped["User"] = relationship(foreign_keys=[doctor_id])
    creator: Mapped["User"] = relationship(foreign_keys=[created_by])
    handler: Mapped["User | None"] = relationship(foreign_keys=[handled_by])
