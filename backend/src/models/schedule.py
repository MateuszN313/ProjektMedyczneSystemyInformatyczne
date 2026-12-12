import uuid
from datetime import datetime

from sqlalchemy import String, DateTime
from sqlalchemy.orm import Mapped, mapped_column

from src.db.session import Base

class ScheduleBlock(Base):
    __tablename__ = 'schedule_blocks'

class Absence(Base):
    __tablename__ = 'absences'