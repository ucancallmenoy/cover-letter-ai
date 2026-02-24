"""Pure text-processing helpers with no side effects."""

import re
import string
from collections import Counter

# Common English stopwords (minimal, dependency-free set).
_STOPWORDS: frozenset[str] = frozenset(
    {
        "a", "an", "the", "and", "or", "but", "if", "in", "on", "at", "to",
        "for", "of", "with", "by", "from", "is", "was", "are", "were", "be",
        "been", "being", "have", "has", "had", "do", "does", "did", "will",
        "would", "could", "should", "may", "might", "shall", "can", "need",
        "must", "it", "its", "you", "your", "we", "our", "they", "their",
        "he", "she", "his", "her", "this", "that", "these", "those", "not",
        "no", "nor", "so", "as", "up", "out", "about", "into", "over",
        "after", "before", "between", "under", "again", "then", "once",
        "here", "there", "when", "where", "why", "how", "all", "each",
        "every", "both", "few", "more", "most", "other", "some", "such",
        "only", "own", "same", "than", "too", "very", "just", "because",
        "through", "during", "while", "also", "who", "whom", "which",
        "what", "am", "able", "across", "any",
    }
)

_PUNCTUATION_TABLE = str.maketrans("", "", string.punctuation)


def extract_keywords(text: str, top_n: int = 10) -> list[str]:
    """Extract the top-N most frequent meaningful keywords from *text*.

    Pipeline:
        1. Lowercase normalisation.
        2. Remove punctuation.
        3. Tokenise on whitespace.
        4. Strip stopwords and tokens shorter than 2 characters.
        5. Frequency count → return top N tokens.

    Args:
        text: Raw input text (e.g. a job description).
        top_n: Number of keywords to return.

    Returns:
        Ordered list of the most frequent keywords.
    """
    normalised = text.lower().translate(_PUNCTUATION_TABLE)
    tokens = normalised.split()
    filtered = [t for t in tokens if t not in _STOPWORDS and len(t) > 1]
    counter = Counter(filtered)
    return [word for word, _ in counter.most_common(top_n)]


def normalise_skills(skills: list[str]) -> set[str]:
    """Return a lowered, stripped set of skill strings.

    Args:
        skills: Raw skill list supplied by the user.

    Returns:
        A set of normalised skill tokens.
    """
    return {s.strip().lower() for s in skills if s.strip()}


def sanitise_text(text: str) -> str:
    """Remove excess whitespace and control characters from *text*.

    Args:
        text: Arbitrary text string.

    Returns:
        Cleaned text.
    """
    return re.sub(r"\s+", " ", text).strip()
