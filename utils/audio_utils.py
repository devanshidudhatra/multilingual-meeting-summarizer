import subprocess
import os
from config import AUDIO_SAMPLE_RATE, AUDIO_CHANNELS

def extract_audio(input_path: str, output_path: str) -> None:
    """
    Extracts audio from a given audio/video file using FFmpeg
    and saves it as WAV in 16 kHz mono (for best STT performance).

    Args:
        input_path (str): Path to the input video/audio file.
        output_path (str): Path where the processed audio will be saved.

    Raises:
        RuntimeError: If FFmpeg fails to extract audio.
    """
    # Make sure output folder exists
    os.makedirs(os.path.dirname(output_path), exist_ok=True)

    try:
        # Construct FFmpeg command
        cmd = [
            "ffmpeg",
            "-i", input_path,             # input file
            "-ac", str(AUDIO_CHANNELS),   # mono channel
            "-ar", str(AUDIO_SAMPLE_RATE),# sampling rate 16kHz
            "-vn",                        # no video
            output_path,
            "-y"                          # overwrite without asking
        ]

        # Run command
        subprocess.run(cmd, check=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
        print(f"[FFmpeg] Audio extracted → {output_path}")

    except subprocess.CalledProcessError as e:
        error_msg = e.stderr.decode("utf-8") if e.stderr else str(e)
        raise RuntimeError(f"FFmpeg audio extraction failed: {error_msg}")
