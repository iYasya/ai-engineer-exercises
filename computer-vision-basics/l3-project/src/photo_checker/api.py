"""HTTP endpoint."""

from __future__ import annotations

from fastapi import FastAPI

from photo_checker.inference import PhotoChecker


def create_app(checker: PhotoChecker) -> FastAPI:
    """Build the app with `POST /check` (multipart field `file`) returning `CheckResponse`.

    Status codes: 200 ok, 415 when the upload is not a decodable image, 422 when `file` is
    missing. The checker is injected so tests can pass one built from fakes.
    """
    raise NotImplementedError
