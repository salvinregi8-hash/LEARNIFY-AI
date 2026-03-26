import nltk
from nltk.corpus import stopwords
from nltk.tokenize import sent_tokenize, word_tokenize
import heapq

# Download once
nltk.download('punkt')
nltk.download('stopwords')

def extract_key_sentences(text, num_sentences=5):
    """
    Extract important sentences from text
    """

    # Tokenize sentences
    sentences = sent_tokenize(text)

    # Tokenize words
    words = word_tokenize(text.lower())

    # Remove stopwords
    stop_words = set(stopwords.words('english'))
    words = [word for word in words if word.isalnum() and word not in stop_words]

    # Word frequency
    freq = {}
    for word in words:
        freq[word] = freq.get(word, 0) + 1

    # Normalize frequencies
    max_freq = max(freq.values())
    for word in freq:
        freq[word] /= max_freq

    # Score sentences
    sentence_scores = {}
    for sent in sentences:
        for word in word_tokenize(sent.lower()):
            if word in freq:
                sentence_scores[sent] = sentence_scores.get(sent, 0) + freq[word]

    # Select top sentences
    key_sentences = heapq.nlargest(num_sentences, sentence_scores, key=sentence_scores.get)

    print("✅ Key sentences extracted")

    return key_sentences