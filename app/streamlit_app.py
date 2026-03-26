import os
os.environ["TOKENIZERS_PARALLELISM"] = "false"

import sys
import os

# Fix import path
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

import streamlit as st

# Import modules
from src.audio_extractor import extract_audio
from src.speech_to_text import transcribe_audio
from src.text_preprocessing import preprocess_text
from src.summarizer import generate_summary
from src.key_sentence_extractor import extract_key_sentences
from src.mcq_generator import generate_mcqs


# ---------------- UI ---------------- #

st.title("🎓 Learnify AI - Interactive MCQ Generator")
st.write("Upload a video and test your understanding with AI-generated questions")

uploaded_file = st.file_uploader("📂 Upload a video file", type=["mp4"])

num_questions = st.number_input(
    "❓ Number of MCQs",
    min_value=1,
    max_value=10,
    value=5
)

if uploaded_file is None:
    st.warning("Please upload a video file to proceed")


# ---------------- PROCESSING ---------------- #

if uploaded_file:

    st.success("✅ Video uploaded successfully!")

    if st.button("🚀 Generate MCQs"):

        with st.spinner("Processing... This may take some time ⏳"):

            # Save video
            with open("temp_video.mp4", "wb") as f:
                f.write(uploaded_file.read())

            # Pipeline
            extract_audio("temp_video.mp4", "temp_audio.wav")
            transcript = transcribe_audio("temp_audio.wav")
            sentences = preprocess_text(transcript)
            summary = generate_summary(sentences)
            key_sentences = extract_key_sentences(summary)
            mcqs = generate_mcqs(" ".join(key_sentences), num_questions)

            # Save to session
            st.session_state["summary"] = summary
            st.session_state["mcqs"] = mcqs

        st.success("✅ Processing completed!")


# ---------------- DISPLAY ---------------- #

if "summary" in st.session_state:
    st.subheader("📄 Summary")
    st.write(st.session_state["summary"])


if "mcqs" in st.session_state:

    st.subheader("❓ Interactive MCQs")

    for i, mcq in enumerate(st.session_state["mcqs"], 1):

        st.write(f"### Q{i}: {mcq['question']}")

        # Unique key using hash (prevents duplicate error)
        radio_key = f"q_{i}_{hash(mcq['question'])}"
        button_key = f"btn_{i}_{hash(mcq['question'])}"

        selected_option = st.radio(
            f"Select your answer for Q{i}:",
            mcq['options'],
            key=radio_key
        )

        if st.button(f"Submit Answer for Q{i}", key=button_key):

            if selected_option == mcq['answer']:
                st.success("✅ Correct Answer!")
            else:
                st.error(f"❌ Wrong Answer! Correct answer is: {mcq['answer']}")

            # Show colored options
            for opt in mcq['options']:
                if opt == mcq['answer']:
                    st.markdown(
                        f"<span style='color:green'>✔ {opt}</span>",
                        unsafe_allow_html=True
                    )
                elif opt == selected_option:
                    st.markdown(
                        f"<span style='color:red'>✘ {opt}</span>",
                        unsafe_allow_html=True
                    )
                else:
                    st.write(opt)

        st.write("---")