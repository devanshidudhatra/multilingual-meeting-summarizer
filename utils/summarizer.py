from openai import OpenAI
from config import OPENAI_API_KEY

client = OpenAI(api_key=OPENAI_API_KEY)

def summarize_text(transcript: str):
    if not transcript or transcript.strip() == "":
        return "No transcript provided.", "No action points."

    try:
        prompt = f"""
        You are an assistant that summarizes meeting transcripts.

        Given the following meeting transcript, do two things:
        1. Provide a concise, clear summary of the meeting.
        2. List all the key action points with bullet points.

        Transcript:
        {transcript}

        Output format:
        Summary:
        <summary here>

        Action Points:
        - <action point 1>
        - <action point 2>
        ...
        """

        response = client.chat.completions.create(
            model="gpt-4o",  # or "gpt-4", "gpt-3.5-turbo"
            messages=[{"role": "user", "content": prompt}],
            temperature=0.5,
            max_tokens=700
        )
        output_text = response.choices[0].message.content.strip()

        if "Action Points:" in output_text:
            parts = output_text.split("Action Points:")
            summary_text = parts.replace("Summary:", "").strip()
            action_points_text = parts[1].strip()
        else:
            summary_text = output_text
            action_points_text = "No structured action points found."

        print(f"[Summarizer] Summary length: {len(summary_text)} chars")
        print(f"[Summarizer] Action points length: {len(action_points_text)} chars")

        return summary_text, action_points_text

    except Exception as e:
        print(f"[Summarizer] Error: {e}")
        return f"Error during summarization: {e}", "Error during summarization"
