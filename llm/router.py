from fastapi import APIRouter, Depends, Request

from llm.service import LLMService
from schemas.llm import LLMRequest, LLMResponse
from security import get_api_key
from rate_limiter import limiter


router = APIRouter(
    prefix="/llm",
    tags=["LLM"],
)


@router.post(
    "/generate",
    response_model=LLMResponse,
    responses={
        401: {"description": "Invalid or missing API Key"},
        429: {"description": "Rate limit exceeded"},
    },
)
@limiter.limit("5/minute")
def generate_response(
    request: Request,
    llm_request: LLMRequest,
    api_key: str = Depends(get_api_key),
):
    service = LLMService()

    response = service.generate_response(llm_request.prompt)

    return LLMResponse(response=response)