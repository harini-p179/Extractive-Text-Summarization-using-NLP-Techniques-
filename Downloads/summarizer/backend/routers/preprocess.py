from fastapi import APIRouter

from models.preprocess import PreprocessRequest, PreprocessResponse
from services.preprocessing import preprocess_text

router = APIRouter()


@router.post("/preprocess", response_model=PreprocessResponse)
async def preprocess(request: PreprocessRequest):
    result = preprocess_text(request.text)
    return PreprocessResponse(**result)
