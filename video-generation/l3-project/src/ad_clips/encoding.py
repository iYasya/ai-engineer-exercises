"""Turning frames into a video file that carries the AI-generation marker."""

from __future__ import annotations

import json
from typing import Protocol

import numpy as np

from ad_clips.models import ClipMetadata, Frame


class VideoEncoder(Protocol):
    def encode(self, frames: list[Frame], fps: int, metadata: ClipMetadata) -> bytes:
        """Encode `frames` at `fps` and embed the AI-generation marker (see `provenance`).

        Raises `ValueError` for an empty frame list or frames of different shapes.
        """
        ...

    def decode(self, video: bytes) -> list[Frame]:
        """Read the frames back from bytes made by `encode` (uint8 `(H, W, 3)` RGB). The
        reproducibility check compares these stored frames with a regenerated clip; a lossy
        codec makes them only near-equal, hence the similarity threshold. Raises `ValueError`
        for bytes this encoder did not produce."""
        ...


class FakeVideoEncoder:
    """Test infrastructure (already working): NOT a real container. The bytes are a
    `FAKEVIDEO` header line, a JSON line with model id, frame count and fps, then the raw frame
    bytes, so worker tests run without ffmpeg. `decode` restores the frames exactly."""

    def __init__(self) -> None:
        self.calls = 0

    def encode(self, frames: list[Frame], fps: int, metadata: ClipMetadata) -> bytes:
        self.calls += 1
        if not frames:
            raise ValueError("no frames")
        if any(f.shape != frames[0].shape for f in frames):
            raise ValueError("frames differ in shape")
        height, width = int(frames[0].shape[0]), int(frames[0].shape[1])
        header = {
            "model_id": metadata.model_id,
            "num_frames": len(frames),
            "fps": fps,
            "height": height,
            "width": width,
        }
        body = b"".join(np.ascontiguousarray(f, dtype=np.uint8).tobytes() for f in frames)
        return b"FAKEVIDEO\n" + json.dumps(header, sort_keys=True).encode() + b"\n" + body

    def decode(self, video: bytes) -> list[Frame]:
        magic, sep, rest = video.partition(b"\n")
        line, sep2, body = rest.partition(b"\n")
        if magic != b"FAKEVIDEO" or not sep or not sep2:
            raise ValueError("not a FakeVideoEncoder video")
        try:
            header = json.loads(line)
            n, h, w = int(header["num_frames"]), int(header["height"]), int(header["width"])
        except (ValueError, KeyError, TypeError) as exc:
            raise ValueError("bad FakeVideoEncoder header") from exc
        if len(body) != n * h * w * 3:
            raise ValueError("frame data length does not match the header")
        flat = np.frombuffer(body, dtype=np.uint8).reshape(n, h, w, 3)
        return [flat[i].copy() for i in range(n)]


class Mp4Encoder:
    """Real H.264 MP4 through `imageio_ffmpeg.write_frames` (the `gpu` extra ships it; import it
    lazily), then `provenance.embed_provenance`. Tests that need it carry the `gpu` marker."""

    def encode(self, frames: list[Frame], fps: int, metadata: ClipMetadata) -> bytes:
        raise NotImplementedError

    def decode(self, video: bytes) -> list[Frame]:
        """Decode the MP4 with `imageio_ffmpeg.read_frames` (lazy import; write the bytes to a
        temporary file first). Frames come back near-equal to the encoded ones, not identical."""
        raise NotImplementedError
