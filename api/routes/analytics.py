from fastapi import APIRouter

from api.schemas.response import (
    ApiResponse
)

from services.dashboard_service import (
    build_dashboard
)

from services.trend_service import (
    build_trends
)


router = APIRouter(
    tags=["Analytics"]
)


@router.get("/dashboard")
def dashboard():

    return ApiResponse(

        success=True,

        message=
        "Dashboard generated",

        data=
        build_dashboard()

    )


@router.get("/trends")
def trends():

    return ApiResponse(

        success=True,

        message=
        "Trend analysis generated",

        data=
        build_trends()

    )