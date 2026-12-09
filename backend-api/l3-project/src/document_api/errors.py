"""Domain errors and the single JSON error format. Implement `register_exception_handlers`."""

from __future__ import annotations

from fastapi import FastAPI


class AppError(Exception):
    """Base of every error the API turns into an `ErrorResponse`."""

    status_code: int = 500
    code: str = "internal_error"

    def __init__(self, message: str = "Internal server error") -> None:
        super().__init__(message)
        self.message = message


class NotAuthenticated(AppError):
    status_code = 401
    code = "not_authenticated"


class Forbidden(AppError):
    status_code = 403
    code = "forbidden"


class DocumentNotFound(AppError):
    status_code = 404
    code = "document_not_found"


class EmailAlreadyRegistered(AppError):
    status_code = 409
    code = "email_already_registered"


class UploadTooLarge(AppError):
    status_code = 413
    code = "upload_too_large"


def register_exception_handlers(app: FastAPI) -> None:
    """Map `AppError`, `RequestValidationError`, `HTTPException` and any other exception
    to `ErrorResponse` with the request id.

    Unknown exceptions become 500 `internal_error`: logged with the traceback,
    never echoed to the client.
    """
    raise NotImplementedError
