from typing import Annotated
from fastapi import Depends, HTTPException, status
from fastapi.security import OAuth2PasswordBearer
from sqlalchemy.ext.asyncio import AsyncSession

from src.db.session import get_db
from src.core.security import decode_token


DbSession = Annotated[AsyncSession, Depends(get_db)]