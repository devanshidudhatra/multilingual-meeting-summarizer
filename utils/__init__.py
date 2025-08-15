# utils/__init__.py
"""
Utility package for the Multilingual Meeting Minutes Summarizer.

This package provides:
- Audio extraction (FFmpeg)
- Database CRUD for MSSQL
- Multilingual transcription with Whisper API
- Meeting summarization and action point extraction
"""

from .audio_utils import extract_audio
from .db_utils import (
    save_file_info_to_db,
    save_transcript_to_db,
    save_summary_and_actions_to_db,
    fetch_meeting_record
)
from .transcription import transcribe_audio_whisper
from .summarizer import summarize_text

__all__ = [
    "extract_audio",
    "save_file_info_to_db",
    "save_transcript_to_db",
    "save_summary_and_actions_to_db",
    "fetch_meeting_record",
    "transcribe_audio_whisper",
    "summarize_text",
]
