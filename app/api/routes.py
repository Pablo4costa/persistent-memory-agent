from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from app.agent.core import Agent

router = APIRouter()
agent = Agent()

class ChatRequest(BaseModel):
    user_id: str
    session_id: str
    message: str

class ChatResponse(BaseModel):
    response: str
    user_id: str
    session_id: str

@router.on_event("startup")
async def startup():
    await agent.initialize()

@router.post("/chat", response_model=ChatResponse)
async def chat(request: ChatRequest):
    try:
        response = await agent.chat(
            user_id=request.user_id,
            session_id=request.session_id,
            message=request.message
        )
        return ChatResponse(
            response=response,
            user_id=request.user_id,
            session_id=request.session_id
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/memories/{user_id}")
async def get_memories(user_id: str):
    try:
        memories = await agent.long_term.load(user_id, limit=20)
        return {"user_id": user_id, "memories": memories}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.delete("/memories/{user_id}/session/{session_id}")
async def clear_session(user_id: str, session_id: str):
    try:
        await agent.short_term.clear(session_id)
        return {"message": "Session cleared"}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))