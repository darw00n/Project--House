from fastapi import APIRouter

router = APIRouter()

@router.get("")
async def list_raid_items():
    return []

@router.post("")
async def create_raid_item():
    return {"message": "RAID item created"}
