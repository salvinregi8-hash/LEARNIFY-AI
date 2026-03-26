import random
from nltk.corpus import wordnet as wn


def generate_distractors(word):
    """
    Generate distractors using WordNet (semantic similarity)
    """

    distractors = []

    try:
        synsets = wn.synsets(word)

        if not synsets:
            return []

        # Get first synset
        synset = synsets[0]

        # Get hypernyms (more general terms)
        hypernyms = synset.hypernyms()

        for hypernym in hypernyms:
            hyponyms = hypernym.hyponyms()

            for hyponym in hyponyms:
                name = hyponym.lemmas()[0].name().replace("_", " ").lower()

                if name != word.lower() and name not in distractors:
                    distractors.append(name)

        return distractors

    except Exception as e:
        print(f"Error generating distractors: {e}")
        return []