from fastapi import APIRouter

from config import (

    APP_NAME,

    APP_VERSION,

    OLLAMA_MODEL

)

from services.repository_service import (
    Repository
)

from repositories.vector_repository import (
    VectorRepository
)


router = APIRouter(
    tags=["Health"]
)


@router.get("/")
def root():

    return {

        "name":
            APP_NAME,

        "version":
            APP_VERSION,

        "status":
            "running"

    }


@router.get("/health")
def health():

    bugs = len(
        Repository.load_bugs()
    )

    tests = len(
        Repository.load_testcases()
    )

    regressions = len(
        Repository.load_regressions()
    )

    vectors = len(
        VectorRepository.load_index()
    )

    return {

        "status":
            "healthy",

        "model":
            OLLAMA_MODEL,

        "bugs":
            bugs,

        "test_suites":
            tests,

        "regressions":
            regressions,

        "vectors":
            vectors

    }