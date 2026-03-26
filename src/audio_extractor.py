import os

def extract_audio(video_path, audio_path):
    """
    Extracts audio from a video file using FFmpeg.
    Converts it to WAV format (16kHz, mono) suitable for Whisper.
    """

    try:
        # Remove existing audio file (prevents overwrite prompt)
        if os.path.exists(audio_path):
            os.remove(audio_path)

        # FFmpeg command
        command = f'ffmpeg -y -i "{video_path}" -vn -acodec pcm_s16le -ar 16000 -ac 1 "{audio_path}"'

        # Execute command
        os.system(command)

        # Check if file created
        if os.path.exists(audio_path):
            print(f"✅ Audio extracted successfully: {audio_path}")
        else:
            print("❌ Audio extraction failed!")

    except Exception as e:
        print(f"❌ Error during audio extraction: {e}")