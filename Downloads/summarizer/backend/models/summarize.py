from typing import Literal

from pydantic import BaseModel, Field


class SummarizeRequest(BaseModel):
    text: str = Field(..., min_length=1)
    method: Literal["tfidf", "textrank"]
    num_sentences: int = Field(..., ge=1)
    reference_summary: str | None = None


class RankedSentence(BaseModel):
    sentence: str
    score: float


class RougeScores(BaseModel):
    rouge1: float
    rouge2: float
    rougeL: float


class SummarizeResponse(BaseModel):
    summary: str
    ranked_sentences: list[RankedSentence]
    rouge: RougeScores | None = None
