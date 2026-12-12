import uuid
from datetime import datetime

from sqlalchemy import String, DateTime
from sqlalchemy.orm import Mapped, mapped_column

from src.db.session import Base

class MedicalRecords(Base):
    __tablename__ = 'medical_records'

class VisitSummary(Base):
    __tablename__ = 'visit_summary'

class MedicalDocument(Base):
    __tablename__ = 'medical_documents'