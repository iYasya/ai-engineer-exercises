# audio-basics, level 3 — Audio preparation for a speech pipeline

The level 3 project of the `audio-basics` skill in the tracker.

## Project

A library or CLI that prepares audio for a speech pipeline: (1) it accepts any format `ffmpeg` can
read and outputs PCM16 mono 16 kHz with correct resampling; (2) VAD splits the recording into speech
segments whose timestamps are saved as JSON; (3) a streaming mode accepts pieces of any size and
emits 20 ms frames with no gaps or duplicates, proven by tests; (4) a per-file report includes
duration, peak level, share of clipped samples and share of speech.

**Stack:** Python, `ffmpeg` (external binary), `numpy`, `scipy`, `soundfile`, Silero VAD (optional extra).

## Scaffold

- `src/audio_prep/models.py` — constants, `SpeechSegment`, `AudioReport`, the `Vad` protocol.
- `src/audio_prep/decode.py` — ffmpeg decoding and WAV writing.
- `src/audio_prep/resample.py` — correct `resample` and the aliasing demo `naive_decimate`.
- `src/audio_prep/framing.py` — `pcm16_to_float32`, `FrameSplitter`, `iter_frames`.
- `src/audio_prep/vad.py` — `EnergyVad` baseline, `SileroVad` adapter, segment JSON, false-trigger count.
- `src/audio_prep/report.py` — peak, clipped share, speech share, `build_report`.
- `src/audio_prep/cli.py` — `run(argv, vad)` and `main`, the `audio-prep` console script
  (`uv run audio-prep INPUT --out OUT.wav --segments segments.json --report`).
- `tests/signals.py` — working helpers: `sine`, `sweep`, `to_pcm16`, `speech_with_pauses` (synthetic
  tone bursts over noise with ground truth; test infrastructure, already working).
- `tests/conftest.py` — the `speech_clip` fixture (the energy-VAD tests use it on purpose; the Silero
  test uses a LibriSpeech phrase mix instead).
- `tests/test_*.py` — a test plan: every test is skipped until you write it.

Stubs raise `NotImplementedError`; their contract is in the docstrings. Change the types if your design
needs it. Not scaffolded: the spectrogram plots and the codec comparison table from the tasks.

Markers, deselected by default via `addopts`: `integration` needs the real `ffmpeg` binary on PATH;
`heavy` needs the optional Silero extra (`uv sync --extra silero`, pulls in torch) and, for the Silero
test, LibriSpeech `test-clean` phrases (manual download, never in the default run). The lock file
includes the extra only if it resolved; see `uv.lock`. `silero_vad` must be imported lazily.

Done when no test is skipped and all checks below pass.

```bash
uv lock && uv sync
uv lock --check
uv run ruff format --check . && uv run ruff check .
uv run mypy
uv run pytest
```
