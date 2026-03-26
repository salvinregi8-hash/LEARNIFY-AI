import random
from src.distractor_generator import generate_distractors


def generate_mcqs(text, num_questions=5):
    """
    Generate MCQs from text with 4 options each
    """

    sentences = text.split(".")
    mcqs = []

    for sentence in sentences:

        if len(mcqs) >= num_questions:
            break

        words = sentence.split()

        if len(words) < 6:
            continue

        # Choose answer (middle word)
        answer = words[len(words)//2].strip().lower()

        # Create question
        question = sentence.replace(answer, "_____")

        # ---------------- DISTRACTORS ---------------- #

        distractors = generate_distractors(answer)

        # Clean distractors
        distractors = list(set([
            d.strip().lower()
            for d in distractors
            if d and d.lower() != answer
        ]))

        # ---------------- FALLBACK ---------------- #

        fallback_words = [
            "model", "data", "system", "process",
            "learning", "algorithm", "network", "training"
        ]

        while len(distractors) < 3:
            word = random.choice(fallback_words)
            if word not in distractors and word != answer:
                distractors.append(word)

        # Keep only 3 distractors
        distractors = distractors[:3]

        # ---------------- FINAL OPTIONS ---------------- #

        options = distractors + [answer]
        random.shuffle(options)

        mcqs.append({
            "question": question.strip(),
            "options": options,
            "answer": answer
        })

    return mcqs