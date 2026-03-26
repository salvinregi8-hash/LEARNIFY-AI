def split_text(text, max_words=200):
    words = text.split()
    chunks = []

    for i in range(0, len(words), max_words):
        chunk = " ".join(words[i:i+max_words])
        chunks.append(chunk)

    return chunks


def generate_summary(sentences):
    from transformers import AutoTokenizer, AutoModelForSeq2SeqLM

    print("🔄 Loading summarization model...")

    model_name = "t5-small"
    tokenizer = AutoTokenizer.from_pretrained(model_name)
    model = AutoModelForSeq2SeqLM.from_pretrained(model_name)

    text = " ".join(sentences)

    chunks = split_text(text)

    final_summary = ""

    print("🔄 Generating summary (chunk-wise)...")

    for chunk in chunks:
        input_text = "summarize: " + chunk

        inputs = tokenizer.encode(
            input_text,
            return_tensors="pt",
            max_length=512,
            truncation=True
        )

        summary_ids = model.generate(
            inputs,
            max_length=120,
            min_length=50,
            num_beams=4
        )

        summary = tokenizer.decode(summary_ids[0], skip_special_tokens=True)
        final_summary += summary + " "

    print("✅ Summary generated")

    return final_summary.strip()