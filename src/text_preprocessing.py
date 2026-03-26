import nltk
import re

# Download tokenizer (only first time)
nltk.download('punkt')

def preprocess_text(text):
    """
    Cleans and splits text into sentences
    """

    # Remove extra spaces
    text = re.sub(r'\s+', ' ', text)

    # Remove unwanted characters (basic clean)
    text = re.sub(r'[^a-zA-Z0-9.,? ]', '', text)

    # Split into sentences
    sentences = nltk.sent_tokenize(text)

    print("✅ Text preprocessing completed")

    return sentences