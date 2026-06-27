from fastapi import APIRouter
from schemas import PlaygroundRequest
from services.llm_services import generate_response

router = APIRouter()


@router.post("/playground")
async def get_playground_text(request: PlaygroundRequest):
    return await generate_response(text=request.text, query=request.query)
