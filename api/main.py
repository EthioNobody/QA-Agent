from fastapi import (
    FastAPI
)

from config import (

    APP_NAME,

    APP_VERSION

)

from api.middleware import (
    log_requests
)

from api.exceptions import (
    global_exception_handler
)

from api.routes.health import (
    router as health_router
)

from api.routes.ask import (
    router as ask_router
)

from api.routes.search import (
    router as search_router
)

from api.routes.analytics import (
    router as analytics_router
)

from api.routes.generation import (
    router as generation_router
)

from api.routes.upload import (
    router as upload_router
)


app = FastAPI(

    title=APP_NAME,

    version=APP_VERSION,

    description="""
Local-first QA Intelligence Platform

Features:

- Requirement Analysis
- Test Case Generation
- Bug Intelligence
- Regression Planning
- Semantic Search
- RAG Assistant
- Dashboard Analytics
- Trend Analysis
"""

)


app.middleware(
    "http"
)(
    log_requests
)


app.add_exception_handler(

    Exception,

    global_exception_handler

)


API_PREFIX = "/api/v1"


app.include_router(
    health_router,
    prefix=API_PREFIX
)

app.include_router(
    ask_router,
    prefix=API_PREFIX
)

app.include_router(
    search_router,
    prefix=API_PREFIX
)

app.include_router(
    analytics_router,
    prefix=API_PREFIX
)

app.include_router(
    generation_router,
    prefix=API_PREFIX
)

app.include_router(
    upload_router,
    prefix=API_PREFIX
)