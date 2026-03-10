import os

class Config:

    BASE_DIR = os.path.abspath(os.path.dirname(__file__))

    UPLOAD_FOLDER = os.path.join(os.getcwd(), "uploads")

    ALLOWED_EXTENSIONS = {"wav", "webm", "mp3"}

    MAX_CONTENT_LENGTH = 50 * 1024 * 1024