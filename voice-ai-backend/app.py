from app import create_app
from app.services.task_service import init_db

# Initialize database
init_db()

# Create Flask app
app = create_app()


if __name__ == "__main__":
    print("Starting Voice AI Assistant Backend...")
    app.run(debug=True, host="0.0.0.0", port=5000)