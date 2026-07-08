import re

import nltk
from nltk.corpus import stopwords
from nltk.tokenize import sent_tokenize, word_tokenize
from sentence_transformers import SentenceTransformer

_MODEL: SentenceTransformer | None = None
_NLTK_READY = False


def _ensure_nltk_data() -> None:
    global _NLTK_READY
    if _NLTK_READY:
        return

    for resource in ("punkt", "punkt_tab", "stopwords"):
        nltk.download(resource, quiet=True)

    _NLTK_READY = True


def _get_model() -> SentenceTransformer:
    global _MODEL
    if _MODEL is None:
        _MODEL = SentenceTransformer("all-MiniLM-L6-v2")
    return _MODEL


def _clean_text(text: str) -> str:
    text = re.sub(r"[^\w\s.!?]", " ", text)
    text = re.sub(r"\s+", " ", text).strip()
    return text


def preprocess_text(text: str) -> dict:
    _ensure_nltk_data()

    cleaned = _clean_text(text)
    sentences = sent_tokenize(cleaned) if cleaned else []
    stop_words = set(stopwords.words("english"))

    tokens: list[list[str]] = []
    for sentence in sentences:
        words = word_tokenize(sentence.lower())
        filtered = [word for word in words if word.isalnum() and word not in stop_words]
        tokens.append(filtered)

    if sentences:
        embeddings = _get_model().encode(sentences).tolist()
    else:
        embeddings = []

    return {
        "sentences": sentences,
        "tokens": tokens,
        "embeddings": embeddings,
    }
