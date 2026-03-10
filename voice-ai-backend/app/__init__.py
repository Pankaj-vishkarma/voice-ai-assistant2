from flask import Flask, send_from_directory
from flask_cors import CORS
import os


def create_app():

    app = Flask(__name__)

    # -----------------------------
    # Enable CORS
    # -----------------------------
    CORS(app)

    # -----------------------------
    # Base directory
    # -----------------------------
    BASE_DIR = os.path.abspath(os.path.dirname(os.path.dirname(__file__)))

    # -----------------------------
    # Configurations
    # -----------------------------
    app.config["UPLOAD_FOLDER"] = os.path.join(BASE_DIR, "uploads")
    app.config["AUDIO_FOLDER"] = os.path.join(BASE_DIR, "audio_responses")

    # Ensure folders exist
    os.makedirs(app.config["UPLOAD_FOLDER"], exist_ok=True)
    os.makedirs(app.config["AUDIO_FOLDER"], exist_ok=True)

    # -----------------------------
    # Health check route
    # -----------------------------
    @app.route("/")
    def home():

        return {"success": True, "message": "Voice AI Backend Running"}

    # -----------------------------
    # Serve AI generated audio
    # -----------------------------
    @app.route("/audio/<filename>")
    def serve_audio(filename):

        return send_from_directory(app.config["AUDIO_FOLDER"], filename)

    # -----------------------------
    # Import routes
    # -----------------------------
    from app.routes.voice_routes import voice_routes
    from app.routes.task_routes import task_routes
    from app.routes.intent_routes import intent_routes

    # -----------------------------
    # Register blueprints
    # -----------------------------
    app.register_blueprint(voice_routes, url_prefix="/api")
    app.register_blueprint(task_routes, url_prefix="/api")
    app.register_blueprint(intent_routes, url_prefix="/api")

    return app
