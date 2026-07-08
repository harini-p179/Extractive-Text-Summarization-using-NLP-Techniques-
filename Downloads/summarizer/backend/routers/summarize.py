from fastapi import APIRouter

from models.summarize import SummarizeRequest, SummarizeResponse
from services.evaluation import evaluate_summary
from services.summarizer import summarize_text

router = APIRouter()


@router.post("/summarize", response_model=SummarizeResponse)
async def summarize(request: SummarizeRequest):
    result = summarize_text(
        text=request.text,
        method=request.method,
        num_sentences=request.num_sentences,
    )

    if request.reference_summary is not None:
        result["rouge"] = evaluate_summary(
            generated=result["summary"],
            reference=request.reference_summary,
        )

    return SummarizeResponse(**result)
