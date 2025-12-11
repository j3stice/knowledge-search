import string
import math
import re
from collections import defaultdict

def search(index, query):
    """
    Search the inverted index using TF-IDF ranking.
    Returns list of tuples: (filename, snippet), sorted by relevance.
    """
    query_words = query.lower().translate(str.maketrans('', '', string.punctuation)).split()
    file_scores = defaultdict(float)  # Store TF-IDF scores per file
    total_files = len({fname for word_dict in index.values() for fname in word_dict})

    for word in query_words:
        if word in index:
            doc_count = len(index[word])  # Number of files containing the word
            idf = math.log((total_files + 1) / (doc_count + 1)) + 1  # IDF formula

            for fname, count in index[word].items():
                tf = count  # Term frequency in this file
                file_scores[fname] += tf * idf  # Add TF-IDF to file's score

    # Sort files by descending score
    ranked_files = sorted(file_scores.items(), key=lambda x: x[1], reverse=True)

    results = []
    for fname, _ in ranked_files:
        # Read file content to create snippet
        with open(f"data/{fname}", 'r', encoding='utf-8') as f:
            text = f.read()
            snippet_match = None
            for q in query_words:
                snippet_match = re.search(r"(.{0,30}" + re.escape(q) + r".{0,30})", text, re.IGNORECASE)
                if snippet_match:
                    break
            snippet = snippet_match.group(0) if snippet_match else text[:60]

            # Highlight query words
            for q in query_words:
                snippet = re.sub(f"(?i)({re.escape(q)})", r"<mark>\1</mark>", snippet)

            results.append((fname, snippet))

    return results