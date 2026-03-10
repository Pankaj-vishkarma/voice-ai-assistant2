import subprocess
import os
import uuid

OUTPUT_FOLDER = "audio_responses"
PUBLIC_AUDIO_PATH = "/audio"

# Piper paths (change if needed)
PIPER_PATH = r"C:\Users\dell\Downloads\piper_windows_amd64\piper\piper.exe"
PIPER_MODEL = (
    r"C:\Users\dell\Downloads\piper_windows_amd64\piper\en_US-lessac-medium.onnx"
)

# Ensure audio folder exists
os.makedirs(OUTPUT_FOLDER, exist_ok=True)


def generate_voice(text):

    try:

        if not text:
            return None

        filename = f"response_{uuid.uuid4().hex}.wav"
        output_file = os.path.join(OUTPUT_FOLDER, filename)

        command = [PIPER_PATH, "--model", PIPER_MODEL, "--output_file", output_file]

        subprocess.run(
            command,
            input=text.encode("utf-8"),
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL,
            check=True,
            timeout=20,
        )

        # Cleanup old audio files
        cleanup_old_audio()

        return f"{PUBLIC_AUDIO_PATH}/{filename}"

    except subprocess.TimeoutExpired:

        print("TTS ERROR: Piper timeout")

        return None

    except Exception as e:

        print("TTS ERROR:", e)

        return None


def cleanup_old_audio(max_files=50):

    try:

        files = sorted(
            [
                os.path.join(OUTPUT_FOLDER, f)
                for f in os.listdir(OUTPUT_FOLDER)
                if f.endswith(".wav")
            ],
            key=os.path.getmtime,
        )

        if len(files) > max_files:

            for f in files[:-max_files]:
                os.remove(f)

    except Exception as e:

        print("Audio cleanup error:", e)
