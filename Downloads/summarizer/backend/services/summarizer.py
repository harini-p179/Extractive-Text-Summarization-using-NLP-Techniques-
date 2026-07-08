from typing import Literal

import networkx as nx
import numpy as np
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

from services.preprocessing import preprocess_text

Method = Literal["tfidf", "textrank"]


def _token_docs(tokens: list[list[str]]) -> list[str]:
    return [" ".join(token_list) for token_list in tokens]


def _build_tfidf_matrix(tokens: list[list[str]]):
    docs = _token_docs(tokens)
    if not docs or all(not doc for doc in docs):
        return None, docs

    vectorizer = TfidfVectorizer()
    matrix = vectorizer.fit_transform(docs)
    return matrix, docs


def _score_tfidf(tokens: list[list[str]]) -> list[float]:
    matrix, docs = _build_tfidf_matrix(tokens)
    if matrix is None:
        return []

    if len(docs) == 1:
        return [1.0]

    centroid = np.asarray(matrix.mean(axis=0))
    return cosine_similarity(matrix, centroid).flatten().tolist()


def _score_textrank(tokens: list[list[str]]) -> list[float]:
    matrix, docs = _build_tfidf_matrix(tokens)
    if matrix is None:
        return []

    if len(docs) == 1:
        return [1.0]

    similarity = cosine_similarity(matrix)
    graph = nx.Graph()
    graph.add_nodes_from(range(len(docs)))

    for i in range(len(docs)):
        for j in range(i + 1, len(docs)):
            weight = similarity[i, j]
            if weight > 0:
                graph.add_edge(i, j, weight=weight)

    if graph.number_of_edges() == 0:
        return [1.0 / len(docs)] * len(docs)

    pagerank_scores = nx.pagerank(graph, weight="weight")
    return [pagerank_scores[i] for i in range(len(docs))]


def _select_top_indices(scores: list[float], num_sentences: int) -> list[int]:
    if not scores:
        return []

    ranked = sorted(
        range(len(scores)),
        key=lambda index: scores[index],
        reverse=True,
    )
    limit = min(num_sentences, len(scores))
    top_indices = set(ranked[:limit])
    return [index for index in range(len(scores)) if index in top_indices]


def summarize_text(text: str, method: Method, num_sentences: int) -> dict:
    preprocessed = preprocess_text(text)
    sentences = preprocessed["sentences"]
    tokens = preprocessed["tokens"]

    if not sentences:
        return {"summary": "", "ranked_sentences": []}

    if method == "tfidf":
        scores = _score_tfidf(tokens)
    elif method == "textrank":
        scores = _score_textrank(tokens)
    else:
        raise ValueError(f"Unsupported method: {method}")

    selected_indices = _select_top_indices(scores, num_sentences)
    summary = " ".join(sentences[index] for index in selected_indices)

    ranked_sentences = [
        {"sentence": sentences[index], "score": scores[index]}
        for index in sorted(
            range(len(sentences)),
            key=lambda index: scores[index],
            reverse=True,
        )
    ]

    return {
        "summary": summary,
        "ranked_sentences": ranked_sentences,
    }
