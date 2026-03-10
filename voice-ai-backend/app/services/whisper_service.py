from faster_whisper import WhisperModel


# ---------------------------------
# LOAD MODEL ONCE (SERVER START)
# ---------------------------------

# Better accuracy than "small"
model = WhisperModel(
    "medium.en",
    device="cpu",
    compute_type="int8",
)


# Minimum confidence threshold
MIN_AVG_LOGPROB = -1.2


def transcribe_audio(audio_path):

    try:

        # ---------------------------------
        # TRANSCRIBE AUDIO
        # ---------------------------------

        segments, info = model.transcribe(
            audio_path,
            beam_size=5,
            best_of=5,
            temperature=0,
            vad_filter=True,
            vad_parameters=dict(min_silence_duration_ms=500),
            condition_on_previous_text=False,
        )

        text_segments = []
        avg_probs = []

        for segment in segments:

            segment_text = segment.text.strip()

            if segment_text:
                text_segments.append(segment_text)

            if hasattr(segment, "avg_logprob"):
                avg_probs.append(segment.avg_logprob)

        text = " ".join(text_segments).strip()

        print("TRANSCRIBED TEXT:", text)

        # ---------------------------------
        # EMPTY SPEECH CHECK
        # ---------------------------------

        if not text:
            print("EMPTY SPEECH DETECTED")
            return ""

        # ---------------------------------
        # CONFIDENCE FILTER
        # ---------------------------------

        if avg_probs:

            avg_conf = sum(avg_probs) / len(avg_probs)

            print("WHISPER CONFIDENCE:", avg_conf)

            if avg_conf < MIN_AVG_LOGPROB:

                print("LOW CONFIDENCE SPEECH IGNORED")

                return ""

        # ---------------------------------
        # REMOVE GARBAGE SHORT TEXT
        # ---------------------------------

        if len(text) <= 2:
            print("SHORT GARBAGE SPEECH IGNORED")
            return ""

        # ---------------------------------
        # NORMALIZE TEXT
        # ---------------------------------

        text = text.lower().strip()

        # ---------------------------------
        # REMOVE COMMON WHISPER HALLUCINATIONS
        # ---------------------------------

        hallucinations = [
            "thank you",
            "thanks for watching",
            "music",
            "bye",
            "see you",
        ]

        for phrase in hallucinations:

            if phrase in text and len(text) < 15:

                print("HALLUCINATION REMOVED:", text)

                return ""

        return text

    except Exception as e:

        print("WHISPER ERROR:", str(e))

        return ""
