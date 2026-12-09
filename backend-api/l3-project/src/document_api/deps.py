"""Request dependencies. Implement the functions below."""

from __future__ import annotations

from typing import Annotated

from fastapi import Depends, Request
from fastapi.security import OAuth2PasswordBearer
from sqlalchemy.ext.asyncio import AsyncSession, async_sessionmaker

from document_api.config import Settings
from document_api.db import get_session, get_sessionmaker
from document_api.models import User
from document_api.storage import FileStorage

oauth2_scheme = OAuth2PasswordBearer(tokenUrl="/auth/token")


def get_settings(request: Request) -> Settings:
    """The `Settings` stored on `app.state` by `create_app`."""
    raise NotImplementedError


def get_storage(request: Request) -> FileStorage:
    """The `FileStorage` stored on `app.state` by `create_app`."""
    raise NotImplementedError


# scope="function": the session commits and closes when the handler returns, before
# the response and before background tasks (which open their own session).
SessionDep = Annotated[AsyncSession, Depends(get_session, scope="function")]
SessionmakerDep = Annotated[async_sessionmaker[AsyncSession], Depends(get_sessionmaker)]
SettingsDep = Annotated[Settings, Depends(get_settings)]
StorageDep = Annotated[FileStorage, Depends(get_storage)]


async def get_current_user(
    token: Annotated[str, Depends(oauth2_scheme)],
    session: SessionDep,
    settings: SettingsDep,
) -> User:
    """Decode the bearer token and load the user; `NotAuthenticated` if either fails."""
    raise NotImplementedError


CurrentUser = Annotated[User, Depends(get_current_user)]
