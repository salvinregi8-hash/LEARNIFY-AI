import os
import subprocess

def extract_audio(video_path, output_audio_path):
    """
    Extracts audio from a video file using FFmpeg.

    Parameters:
    video_path (str): Path to input video file
    output_audio_path (str): Path to save extracted audio (.wav)
    """

    # Check if input file exists
    if not os.path.exists(video_path):
        raise FileNotFoundError(f"Video file not found: {video_path}")

    # FFmpeg command
    command = [
        "ffmpeg",
        "-i", video_path,
        "-vn",                # no video
        "-acodec", "pcm_s16le",  # high-quality WAV format
        "-ar", "16000",      # sample rate (important for Whisper)
        "-ac", "1",          # mono audio
        output_audio_path
    ]

    try:
        subprocess.run(command, check=True)
        print(f"✅ Audio extracted successfully: {output_audio_path}")

    except subprocess.CalledProcessError as e:
        print("❌ Error during audio extraction")
        print(e)