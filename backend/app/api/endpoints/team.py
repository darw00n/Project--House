from fastapi import APIRouter

router = APIRouter()

@router.get("")
async def list_team_members():
    return []

@router.post("")
async def add_team_member():
    return {"message": "Team member added"}
