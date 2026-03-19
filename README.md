# 🎓 LEARNIFY AI — AI MCQ & Summary Generator

> is an AI-powered learning assistant that transforms educational audio/video content into structured learning material.

The system automatically:

🎧 Converts speech to text

📝 Generates concise lecture summaries

❓ Creates multiple-choice questions (MCQs) with answers

This helps students revise faster and reduces manual effort for educators in creating assessments.

---

## 🏗️ System Architecture

Input Video/Audio
        ↓
Audio Extraction
        ↓
Speech-to-Text (Whisper)
        ↓
Transcript
        ↓
 ┌───────────────┬────────────────┐
 │               │                │
Summary Model    Key Sentence     │
(BART/T5)        Extraction       │
 │               │                │
Lecture Summary  MCQ Generation   │
 └───────────────┴────────────────┘
        ↓
Final Output (Summary + MCQs)

---

## 🗂️ Project Structure

```
mcq_ai_learning_assistant/
│
├── data/
│   ├── audio/
│   └── video/
│
├── src/
│   ├── audio_extractor.py
│   ├── speech_to_text.py
│   ├── text_preprocessing.py
│   ├── summarizer.py
│   ├── key_sentence_extractor.py
│   ├── question_generator.py
│   └── distractor_generator.py
│
├── app/
│   └── streamlit_app.py
│
├── models/
├── notebooks/
├── docs/
│
├── requirements.txt
└── README.md
```
## ⚙️ Tech Stack

---
Language: Python
Speech Recognition: Whisper
NLP Libraries: spaCy, NLTK
Deep Learning: HuggingFace Transformers
Summarization Model: BART
Question Generation Model: T5
Video Processing: FFmpeg / MoviePy
Web Interface: Streamlit

---

## 🔄 Workflow

---
Upload lecture video/audio
Extract audio from video
Convert speech → text
Generate lecture summary
Extract key concepts
Generate MCQs
Display results

---
## 🚀 Quick Start

### 1. Prerequisites

- Python 3.10+
- FFmpeg installed on your system

**Install FFmpeg:**
```bash
# Ubuntu/Debian
sudo apt install ffmpeg

# macOS
brew install ffmpeg

# Windows — download from https://ffmpeg.org/download.html
```

### 2. Clone & Install

```bash
git clone https://github.com/your-username/mcq_ai_learning_assistant.git
cd mcq_ai_learning_assistant

python -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate

pip install -r requirements.txt

# Download spaCy model
python -m spacy download en_core_web_sm
```

### 3. Run the App

```bash
streamlit run app/streamlit_app.py
```

Open [http://localhost:8501](http://localhost:8501) in your browser.

---

## 🧩 Using Individual Modules

Each module can be used independently:

```python
from src.audio_extractor import prepare_audio
from src.speech_to_text import transcribe_audio
from src.text_preprocessing import preprocess
from src.summarizer import summarize
from src.key_sentence_extractor import extract_key_sentences, extract_key_concepts
from src.question_generator import generate_questions
from src.distractor_generator import build_mcq_set

# 1. Prepare audio (extracts from video if needed)
audio_path = prepare_audio("data/lecture.mp4", output_dir="data/")

# 2. Transcribe
transcript = transcribe_audio(audio_path, model_size="base")

# 3. Preprocess
processed = preprocess(transcript["text"])

# 4. Summarize
summary = summarize(processed["cleaned_text"])

# 5. Extract concepts
key_sentences = extract_key_sentences(processed["sentences"], top_n=10)
key_concepts  = extract_key_concepts(processed["cleaned_text"], top_n=20)

# 6. Generate questions
qa_pairs = generate_questions(key_sentences, key_concepts=key_concepts, num_questions=5)

# 7. Build MCQs
mcqs = build_mcq_set(qa_pairs, key_concepts=key_concepts)

for i, mcq in enumerate(mcqs, 1):
    print(f"Q{i}: {mcq['question']}")
    for j, opt in enumerate(mcq['options']):
        marker = "✓" if j == mcq['answer_index'] else " "
        print(f"  [{marker}] {opt}")
    print()
```

---

## ⚙️ Configuration

| Setting | Default | Description |
|---|---|---|
| Whisper model | `base` | `tiny` / `base` / `small` / `medium` / `large` |
| BART model | `facebook/bart-large-cnn` | Can swap for `google/pegasus-xsum` |
| T5 QG model | `valhalla/t5-base-qg-hl` | Highlight-based question generation |
| Number of MCQs | 5 | Adjustable via Streamlit sidebar |

---

## 🔮 Future Work

- 🌍 Multi-language support
- 📊 Difficulty level classification
- 🔗 LMS integration (Moodle, Canvas)
- ⚡ Real-time transcription for live lectures
- 📤 Export to PDF / GIFT format for Moodle

---

## 📄 License

MIT License — see `LICENSE` for details.