"""Auth endpoints. Implement the handlers below; keep them thin (call `AuthService`)."""

from __future__ import annotations

from typing import Annotated

from fastapi import APIRouter, Depends, status
from fastapi.security import OAuth2PasswordRequestForm

from document_api.deps import CurrentUser, SessionDep, SettingsDep
from document_api.models import User
from document_api.schemas import ErrorResponse, Token, UserCreate, UserRead

router = APIRouter(prefix="/auth", tags=["auth"])


@router.post(
    "/register",
    response_model=UserRead,
    status_code=status.HTTP_201_CREATED,
    responses={409: {"model": ErrorResponse}},
)
async def register(data: UserCreate, session: SessionDep, settings: SettingsDep) -> User:
    raise NotImplementedError


@router.post("/token", response_model=Token, responses={401: {"model": ErrorResponse}})
async def login(
    form: Annotated[OAuth2PasswordRequestForm, Depends()],
    session: SessionDep,
    settings: SettingsDep,
) -> Token:
    """OAuth2 password flow: `username` is the email."""
    raise NotImplementedError


@router.get("/me", response_model=UserRead, responses={401: {"model": ErrorResponse}})
async def me(user: CurrentUser) -> User:
    raise NotImplementedError
