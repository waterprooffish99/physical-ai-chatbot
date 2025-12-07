from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from ..models.user import User
from ..models.chat import ChatSession, ChatMessage
from .. import schemas
from ..services.rag_service import rag_service
from ..database import SessionLocal
import uuid

router = APIRouter()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.post("/chat/", response_model=schemas.ChatResponse)
async def chat(request: schemas.ChatRequest, db: Session = Depends(get_db)):
    # FIX: Convert UUID to string before querying because SQLite stores it as a string
    user_id_str = str(request.user_id)
    
    user = db.query(User).filter(User.id == user_id_str).first()
    if not user:
        raise HTTPException(status_code=404, detail=f"User {user_id_str} not found")

    # Get or create session
    session = None
    if request.session_id:
        session_id_str = str(request.session_id)
        session = db.query(ChatSession).filter(ChatSession.id == session_id_str).first()

    if not session:
        session = ChatSession(user_id=user.id)
        db.add(session)
        db.commit()
        db.refresh(session)

    # Save user message
    user_message = ChatMessage(
        session_id=session.id,
        role="user",
        content=request.query_text,
        source_text=request.source_text,
    )
    db.add(user_message)
    db.commit()

    # Get AI response
    try:
        answer = await rag_service.process_query(request.source_text, request.query_text, request.use_skills)
    except Exception as e:
        print(f"RAG Error: {e}")
        answer = "I'm having trouble thinking right now. (RAG Error)"

    # Save assistant message
    assistant_message = ChatMessage(
        session_id=session.id,
        role="assistant",
        content=answer,
    )
    db.add(assistant_message)
    db.commit()

    return schemas.ChatResponse(answer_text=answer)

@router.get("/chat/{session_id}", response_model=list[schemas.ChatMessage])
def get_chat_history(session_id: uuid.UUID, db: Session = Depends(get_db)):
    session_id_str = str(session_id)
    messages = db.query(ChatMessage).filter(ChatMessage.session_id == session_id_str).order_by(ChatMessage.created_at).all()
    if not messages:
        raise HTTPException(status_code=404, detail="Session not found")
    return messages
