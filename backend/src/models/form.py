import uuid
from datetime import datetime

from sqlalchemy import String, DateTime
from sqlalchemy.orm import Mapped, mapped_column

from src.db.session import Base

class VisitForm(Base):
    __tablename__ = 'visit_forms'

class FormField(Base):
    __tablename__ = 'form_fields'

class FormAssignment(Base):
    __tablename__ = 'form_assignments'

class FormSubmission(Base):
    __tablename__ = 'form_submissions'

class FormAnswer(Base):
    __tablename__ = 'form_answers'