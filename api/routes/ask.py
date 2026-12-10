from fastapi import APIRouter

from api.schemas.api import (
    QuestionRequest
)

from api.schemas.response import (
    ApiResponse
)

from agents.rag_agent import (
    ask_knowledge_base
)


router = APIRouter(
    tags=["RAG"]
)


@router.post("/ask")
def ask(
    payload:
    QuestionRequest
):

    result = (

        ask_knowledge_base(

            payload.question

        )

    )

    return ApiResponse(

        success=True,

        message=
        "Answer generated",

        data=result

    )