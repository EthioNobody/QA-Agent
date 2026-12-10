from fastapi import (
    APIRouter,
    HTTPException
)

from api.schemas.api import (
    TextRequest,
    BugIdRequest
)

from agents.requirement_agent import (
    analyze
)

from agents.testcase_agent import (
    generate
)

from agents.bug_agent import (
    create_bug
)

from agents.regression_agent import (
    generate_regression
)

from services.repository_service import (
    Repository
)


router = APIRouter(
    tags=["Generation"]
)


@router.post(
    "/analyze"
)
def analyze_requirement(
    payload:
    TextRequest
):

    return (
        analyze(
            payload.text
        )
    )


@router.post(
    "/generate-tests"
)
def generate_tests(
    payload:
    TextRequest
):

    analysis = (

        analyze(
            payload.text
        )

    )

    return (
        generate(
            analysis
        )
    )


@router.post(
    "/bug"
)
def create_bug_endpoint(
    payload:
    TextRequest
):

    return (

        create_bug(

            payload.text

        )

    )


@router.post(
    "/regress"
)
def generate_regression_endpoint(
    payload:
    BugIdRequest
):

    bug = (

        Repository.get_bug_by_id(

            payload.bug_id

        )

    )

    if not bug:

        raise HTTPException(

            status_code=404,

            detail=
            "Bug not found"

        )

    return (

        generate_regression(

            bug

        )

    )