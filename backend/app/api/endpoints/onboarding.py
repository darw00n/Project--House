from fastapi import APIRouter

router = APIRouter()

@router.post("")
async def create_onboarding():
    return {"message": "Onboarding created"}

@router.get("/{token}")
async def get_onboarding():
    return {"steps": []}
