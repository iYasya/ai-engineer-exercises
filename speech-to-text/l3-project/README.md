# speech-to-text, level 3 — Call Transcription Service

The level 3 project of the `speech-to-text` skill in the tracker.

## Project

A call transcription service: (1) it accepts a recording and returns a transcript with word timestamps and speaker labels as JSON and SRT; (2) a reproducible eval script computes normalised WER on 20+ LibriSpeech `test-clean` clips and DER on 5+ AMI (`edinburghcstr/ami`) segments with reference RTTM, and prints a table engine | WER | DER | RTF | $ per audio hour; (3) files longer than an hour (for example 70 min of concatenated LibriSpeech `test-clean` with the joined reference) are processed in parts with no lost or duplicated words at the boundaries, checked by a test; (4) a local (`faster-whisper`) or an API engine with word timestamps is chosen by config, and RTF and cost per audio hour are logged. (Paid STT API, < $1; pyannote needs a free HF token.)

**Stack:** `faster-whisper` (local) and one provider STT API behind a Protocol (Deepgram `nova-3`, which
returns `words[].start/end`, called over REST with `httpx2`; OpenAI only through the deprecated
`whisper-1`, so not used), `pyannote.audio` diarization (free HF token), `jiwer`, pydantic.

## Scaffold

- `src/call_transcriber/models.py` — `Word`, `SpeakerTurn`, `Transcript`, `ChunkWindow`, `RunMetrics`.
- `src/call_transcriber/config.py` — `Settings`, `load_settings`. Prices are inputs, no defaults.
- `src/call_transcriber/engines.py` — `SttEngine` Protocol, `ScriptedEngine` (working fake, returns
  scripted words overlapping the window), `LocalWhisperEngine`, `ApiEngine` (reads the key from `DEEPGRAM_API_KEY`), `build_engine`.
- `src/call_transcriber/diarization.py` — `Diarizer` Protocol, `ScriptedDiarizer` (working fake),
  `PyannoteDiarizer`, `assign_speakers`.
- `src/call_transcriber/chunking.py` — `plan_chunks`, `merge_chunks`.
- `src/call_transcriber/render.py` — `to_json`, `to_srt`.
- `src/call_transcriber/metrics.py` — `normalize_text`, `wer`, `der`.
- `src/call_transcriber/service.py` — `compute_metrics`, `TranscriptionService`.
- `src/call_transcriber/evaluation.py` — `WerClip`, `DerSegment`, `load_manifest`,
  `load_rttm`, `evaluate` (WER, DER, RTF, cost), `format_table`.
- `src/call_transcriber/cli.py` — `probe_duration` (ffprobe) and `main` for the `call-transcriber`
  script: `transcribe` (JSON + SRT files) and `eval` (the reproducible eval table).
- `tests/conftest.py` — `script_words`, `script_turns` (a 3-minute scripted call; scale it up for the
  two-hour boundary test). `tests/test_*.py` — a test plan: every test is skipped until you write it.

Heavy dependencies (`faster-whisper`, `pyannote.audio`, `httpx2`) are optional extras: `uv sync`
works without them; install with `uv sync --extra local` / `--extra api`. The extras are resolved in
`uv.lock`. Tests marked `integration` (ffmpeg, real audio),
`live` (real API) and `heavy` (local models) are deselected by default in `addopts`; run them with
`uv run pytest -m heavy` etc.

Deliverables outside the scaffold: the manifest of 20+ LibriSpeech `test-clean` clips (WER) and 5+ AMI
segments with reference RTTM (DER; single-speaker LibriSpeech cannot give DER), the 70-min concatenated
LibriSpeech file with its joined reference, and the engine comparison table. Downloads are manual and
never run in the default tests.

Stubs raise `NotImplementedError`; their contract is in the docstrings. Change the types if your design needs it.

Done when no test is skipped and all checks below pass.

```bash
uv lock && uv sync
uv lock --check
uv run ruff format --check . && uv run ruff check .
uv run mypy
uv run pytest
```
