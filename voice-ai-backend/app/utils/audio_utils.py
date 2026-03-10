import os
import uuid
from werkzeug.utils import secure_filename

ALLOWED_AUDIO = {".webm", ".wav", ".mp3", ".m4a"}


def save_audio(file, upload_folder):
    """
    Save uploaded audio file safely with unique filename.
    """

    # Ensure upload folder exists
    os.makedirs(upload_folder, exist_ok=True)

    # Secure original filename
    original_name = secure_filename(file.filename)

    # Extract extension
    ext = os.path.splitext(original_name)[1] or ".webm"

    # Validate extension
    if ext.lower() not in ALLOWED_AUDIO:
        raise ValueError("Unsupported audio format")

    # Generate unique filename
    unique_name = f"{uuid.uuid4().hex}{ext}"

    # Final path
    file_path = os.path.join(upload_folder, unique_name)

    # Save file
    file.save(file_path)

    print("AUDIO SAVED:", file_path)

    return file_path