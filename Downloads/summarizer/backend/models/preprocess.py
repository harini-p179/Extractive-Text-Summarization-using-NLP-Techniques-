from pydantic import BaseModel, Field


class PreprocessRequest(BaseModel):
    text: str = Field(..., min_length=1)


class PreprocessResponse(BaseModel):
    sentences: list[str]
    tokens: list[list[str]]
    embeddings: list[list[float]]
