from src.audio_extractor import extract_audio
from src.speech_to_text import transcribe_audio
from src.text_preprocessing import preprocess_text
from src.summarizer import generate_summary
from src.key_sentence_extractor import extract_key_sentences
from src.mcq_generator import generate_mcqs

video_path = "data/video/sample.mp4"
audio_path = "data/audio/output.wav"

# Step 1: Extract audio
extract_audio(video_path, audio_path)

# Step 2: Transcribe
transcript = transcribe_audio(audio_path)

# Step 3: Preprocess
sentences = preprocess_text(transcript)

print("\n--- CLEAN SENTENCES ---\n")
for s in sentences[:5]:
    print(s)

# ✅ Step 4: Summary
summary = generate_summary(sentences)

print("\n--- SUMMARY ---\n")
print(summary)

# ✅ Step 5: Key Sentence Extraction
key_sentences = extract_key_sentences(summary)

print("\n--- KEY SENTENCES ---\n")
for s in key_sentences:
    print(s)

# ✅ ADD USER INPUT HERE
try:
    num_questions = int(input("\nEnter number of MCQs to generate: "))

    if num_questions <= 0:
        print("Number must be positive. Defaulting to 5.")
        num_questions = 5

except:
    num_questions = 5
    print("Invalid input. Defaulting to 5 questions.")

# ✅ Step 6: MCQ Generation (IMPORTANT CHANGE HERE)
mcqs = generate_mcqs(" ".join(key_sentences), num_questions)

print("\n--- MCQs ---\n")
for i, mcq in enumerate(mcqs, 1):
    print(f"Q{i}: {mcq['question']}")
    for opt in mcq['options']:
        print(f" - {opt}")
    print(f"Answer: {mcq['answer']}\n")