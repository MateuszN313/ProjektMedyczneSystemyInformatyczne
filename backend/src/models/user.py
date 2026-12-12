import uuid
from datetime import datetime

from sqlalchemy import String, DateTime
from sqlalchemy.orm import Mapped, mapped_column

from src.db.session import Base

class User(Base):
    __tablename__ = 'users'

class PlatformAdmin(Base):
    __tablename__ = 'platrorm_admins'

class Opinion(Base):
    __tablename__ = 'opinions'