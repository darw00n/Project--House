from fastapi import APIRouter, WebSocket

router = APIRouter()

@router.post("")
async def chat():
    return {"response": "Hello! How can I help you?"}

@router.websocket("/ws")
async def websocket_endpoint(websocket: WebSocket):
    await websocket.accept()
    while True:
        data = await websocket.receive_text()
        await websocket.send_text(f"Echo: {data}")
