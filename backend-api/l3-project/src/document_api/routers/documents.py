"""Document endpoints. Implement the handlers below; keep them thin (call `DocumentService`)."""

from __future__ import annotations

import uuid
from typing import Annotated

from fastapi import APIRouter, BackgroundTasks, Form, Query, UploadFile, status

from document_api.deps import CurrentUser, SessionDep, SessionmakerDep, SettingsDep, StorageDep
from document_api.models import Document
from document_api.schemas import DocumentPage, DocumentRead, DocumentUpdate, ErrorResponse

router = APIRouter(
    prefix="/documents",
    tags=["documents"],
    responses={401: {"model": ErrorResponse}, 404: {"model": ErrorResponse}},
)


@router.post(
    "",
    response_model=DocumentRead,
    status_code=status.HTTP_201_CREATED,
    responses={413: {"model": ErrorResponse}},
)
async def upload_document(
    file: UploadFile,
    title: Annotated[str, Form()],
    user: CurrentUser,
    session: SessionDep,
    settings: SettingsDep,
    storage: StorageDep,
    sessionmaker: SessionmakerDep,
    background: BackgroundTasks,
    description: Annotated[str | None, Form()] = None,
) -> Document:
    """Upload, then schedule `process_document` in `background`."""
    raise NotImplementedError


@router.get("", response_model=DocumentPage)
async def list_documents(
    user: CurrentUser,
    session: SessionDep,
    settings: SettingsDep,
    storage: StorageDep,
    limit: Annotated[int, Query(ge=1, le=100)] = 20,
    offset: Annotated[int, Query(ge=0)] = 0,
) -> DocumentPage:
    raise NotImplementedError


@router.get("/{document_id}", response_model=DocumentRead)
async def get_document(
    document_id: uuid.UUID,
    user: CurrentUser,
    session: SessionDep,
    settings: SettingsDep,
    storage: StorageDep,
) -> Document:
    raise NotImplementedError


@router.patch("/{document_id}", response_model=DocumentRead)
async def update_document(
    document_id: uuid.UUID,
    data: DocumentUpdate,
    user: CurrentUser,
    session: SessionDep,
    settings: SettingsDep,
    storage: StorageDep,
) -> Document:
    raise NotImplementedError


@router.delete("/{document_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_document(
    document_id: uuid.UUID,
    user: CurrentUser,
    session: SessionDep,
    settings: SettingsDep,
    storage: StorageDep,
) -> None:
    raise NotImplementedError
