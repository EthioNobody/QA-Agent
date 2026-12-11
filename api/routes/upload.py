from fastapi import (
    APIRouter,
    UploadFile,
    File,
    HTTPException
)

from agents.requirement_agent import analyze
from services.document_service import DocumentService

router = APIRouter(
    tags=["Documents"]
)


@router.post("/upload")
async def upload_document(

    file: UploadFile = File(...)

):

    if not file.filename:

        raise HTTPException(

            status_code=400,

            detail="Filename missing"

        )

    content = await file.read()

    return {

        "filename":
            file.filename,

        "size":
            len(content)

    }
    
@router.post(
"/analyze-file"
)
async def analyze_file(

    file:
    UploadFile = File(...)

):

    content = (
        await file.read()
    )

    text = (

    DocumentService.read(

            file.filename,

            content

        )

    )

    result = (
    analyze(
            text
        )
    )

    return result