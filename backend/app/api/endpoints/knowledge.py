from fastapi import APIRouter

router = APIRouter()

@router.post("/upload")
async def upload_document():
    return {"message": "Document uploaded"}

@router.get("/search")
async def search_knowledge():
    return {"results": []}
