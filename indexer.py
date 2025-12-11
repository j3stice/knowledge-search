import os
import string
from collections import defaultdict

def build_index(folder):
    """
    Build an inverted index with word frequencies.
    Returns: dict of word -> dict of filename -> count
    """
    index = defaultdict(dict)
    files = os.listdir(folder)

    for fname in files:
        path = os.path.join(folder, fname)
        if os.path.isfile(path):
            with open(path, 'r', encoding='utf-8') as f:
                text = f.read().lower()
                text = text.translate(str.maketrans('', '', string.punctuation))
                words = text.split()
                total_words = len(words)

                word_counts = defaultdict(int)
                for word in words:
                    word_counts[word] += 1  # Count frequency of each word in this file

                # Add counts to index
                for word, count in word_counts.items():
                    index[word][fname] = count

    return index

  
