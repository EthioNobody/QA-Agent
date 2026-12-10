from fastapi import APIRouter

from api.schemas.api import (
    SearchRequest
)

from api.schemas.response import (
    ApiResponse
)

from agents.search_agent import (
    search_knowledge
)

from agents.semantic_search_agent import (
    semantic_search
)


router = APIRouter(
    tags=["Search"]
)


@router.post("/search")
def search(
    payload:
    SearchRequest
):

    result = (

        search_knowledge(

            payload.query

        )

    )

    return ApiResponse(

        success=True,

        message=
        "Search completed",

        data=result

    )


@router.post("/semantic-search")
def semantic(
    payload:
    SearchRequest
):

    result = (

        semantic_search(

            payload.query

        )

    )

    return ApiResponse(

        success=True,

        message=
        "Semantic search completed",

        data=result

    )