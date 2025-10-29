# WhisperStream Local
Offline transcription + optional local summaries. No cloud/API.

## Usage
1) Activate venv: `source .venv/Scripts/activate`
2) Put videos in `input/`
3) Batch transcribe: `python scripts/transcribe_all.py`
4) Summaries: `python scripts/summarize.py`
5) Outputs in `output/txt|srt|vtt|summaries`, logs in `output/logs`.

## Repro
Python 3.12 • FFmpeg: C:\Tools\ffmpeg\ffmpeg\bin\ffmpeg.exe • Whisper model: small
