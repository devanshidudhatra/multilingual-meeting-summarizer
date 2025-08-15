from openai import OpenAI
from config import OPENAI_API_KEY

client = OpenAI(api_key=OPENAI_API_KEY)

def transcribe_audio_whisper(audio_path: str) -> str:
    try:
        with open(audio_path, "rb") as audio_file:
            response = client.audio.transcriptions.create(
                file=audio_file,
                model="whisper-1",
                response_format="text"  # plain text output
            )
        transcript_text = response.text.strip()
        print(f"[Whisper] Transcription completed ({len(transcript_text)} chars)")
        return transcript_text
    except Exception as e:
        print(f"[Whisper] Error: {e}")
        return f"Error during transcription: {e}"
