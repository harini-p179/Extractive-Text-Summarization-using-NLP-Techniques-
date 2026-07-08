from fastapi import APIRouter

from models.summarize import SummarizeRequest, SummarizeResponse
from services.summarizer import summarize_text

router = APIRouter()


@router.post("/summarize", response_model=SummarizeResponse)
async def summarize(request: SummarizeRequest):
    result = summarize_text(
        text=request.text,
        method=request.method,
        num_sentences=request.num_sentences,
    )
    return SummarizeResponse(**result)
