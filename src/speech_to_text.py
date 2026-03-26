import whisper
import os

def transcribe_audio(audio_path):
    """
    Convert audio to text using Whisper
    """

    # Check file exists
    if not os.path.exists(audio_path):
        raise FileNotFoundError(f"Audio file not found: {audio_path}")

    print("🔄 Loading Whisper model...")
    model = whisper.load_model("base")   # balance of speed + accuracy

    print("🔄 Transcribing audio...")
    result = model.transcribe(audio_path)

    transcript = result["text"]

    print("✅ Transcription completed")

    return transcript