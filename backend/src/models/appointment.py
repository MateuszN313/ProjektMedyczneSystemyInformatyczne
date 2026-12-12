import uuid
from datetime import datetime

from sqlalchemy import String, DateTime
from sqlalchemy.orm import Mapped, mapped_column

from src.db.session import Base

class Appointment(Base):
    __tablename__ = 'appointments'

class WaitingListEntry(Base):
    __tablename__ = 'waiting_list_entries'

class WaitlistOffer(Base):
    __tablename__ = 'waitlist_offers'