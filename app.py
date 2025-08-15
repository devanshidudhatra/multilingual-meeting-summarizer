import os
import uuid
from flask import Flask, request, render_template, jsonify
from dotenv import load_dotenv
import logging
import os

# Create logs folder if missing
os.makedirs("logs", exist_ok=True)

# Logging configuration
logging.basicConfig(
    filename="logs/app.log",
    level=logging.INFO,  # can change to DEBUG for more details
    format="%(asctime)s — %(levelname)s — %(message)s",
)

# Load environment variables from .env
load_dotenv()

# Import utility functions
from utils.audio_utils import extract_audio
from utils.db_utils import save_file_info_to_db, save_transcript_to_db, save_summary_and_actions_to_db
from utils.transcription import transcribe_audio_whisper
from utils.summarizer import summarize_text

# Flask config
app = Flask(__name__)
app.config['UPLOAD_FOLDER'] = 'uploads'
app.config['PROCESSED_FOLDER'] = 'processed_audio'

# Ensure folders exist
os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)
os.makedirs(app.config['PROCESSED_FOLDER'], exist_ok=True)

@app.route('/', methods=['GET', 'POST'])
def upload_file():
    """Handle file upload and processing pipeline"""
    if request.method == 'POST':
        meeting_id = request.form.get('meeting_id') or str(uuid.uuid4())
        file = request.files.get('file')

        if not file:
            return "No file uploaded", 400

        if not file.filename.lower().endswith(('.mp3', '.wav', '.mp4', '.mkv')):
            return "Unsupported file type", 400

        # Save uploaded file
        filename = file.filename
        upload_path = os.path.join(app.config['UPLOAD_FOLDER'], filename)
        file.save(upload_path)

        # Save upload details in DB
        save_file_info_to_db(meeting_id, filename, upload_path)

        # Extract audio for transcription
        audio_filename = f"{os.path.splitext(filename)[0]}_audio.wav"
        audio_path = os.path.join(app.config['PROCESSED_FOLDER'], audio_filename)
        extract_audio(upload_path, audio_path)

        # Transcribe and translate to English
        transcript = transcribe_audio_whisper(audio_path)
        save_transcript_to_db(meeting_id, transcript)

        # Summarize & extract action points
        summary, action_points = summarize_text(transcript)
        save_summary_and_actions_to_db(meeting_id, summary, action_points)

        # Return results as JSON
        return jsonify({
            "MeetingID": meeting_id,
            "Transcript": transcript,
            "Summary": summary,
            "ActionPoints": action_points
        })

    # GET request → Show form
    return render_template("index.html")


if __name__ == '__main__':
    app.run(debug=True, port=5000)
