import pymssql
from config import DB_CONFIG


def get_connection():
    """
    Create and return a new MSSQL database connection.
    """
    return pymssql.connect(
        server=DB_CONFIG["server"],
        user=DB_CONFIG["user"],
        password=DB_CONFIG["password"],
        database=DB_CONFIG["database"],
        port=int(DB_CONFIG["port"])
    )


def save_file_info_to_db(meeting_id, filename, filepath):
    """
    Insert new meeting file info into the database.
    """
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("""
        INSERT INTO UploadedFiles (MeetingID, FileName, FilePath)
        VALUES (%s, %s, %s)
    """, (meeting_id, filename, filepath))
    conn.commit()
    cursor.close()
    conn.close()
    print(f"[DB] Saved file info for MeetingID {meeting_id}")


def save_transcript_to_db(meeting_id, transcript):
    """
    Update the transcript for a given MeetingID.
    """
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("""
        UPDATE UploadedFiles
        SET Transcript = %s
        WHERE MeetingID = %s
    """, (transcript, meeting_id))
    conn.commit()
    cursor.close()
    conn.close()
    print(f"[DB] Saved transcript for MeetingID {meeting_id}")


def save_summary_and_actions_to_db(meeting_id, summary, action_points):
    """
    Update the summary and action points for a given MeetingID.
    """
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("""
        UPDATE UploadedFiles
        SET Summary = %s, ActionPoints = %s
        WHERE MeetingID = %s
    """, (summary, action_points, meeting_id))
    conn.commit()
    cursor.close()
    conn.close()
    print(f"[DB] Saved summary and action points for MeetingID {meeting_id}")


def fetch_meeting_record(meeting_id):
    """
    Fetch meeting details from the database by MeetingID.
    """
    conn = get_connection()
    cursor = conn.cursor(as_dict=True)
    cursor.execute("""
        SELECT * FROM UploadedFiles
        WHERE MeetingID = %s
    """, (meeting_id,))
    result = cursor.fetchone()
    cursor.close()
    conn.close()
    return result
