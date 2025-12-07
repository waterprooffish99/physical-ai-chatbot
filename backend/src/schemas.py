from pydantic import BaseModel, ConfigDict
import uuid
from datetime import datetime

class UserBase(BaseModel):
    email: str

class UserCreate(UserBase):
    password: str

class User(UserBase):
    id: uuid.UUID
    is_active: bool = True
    created_at: datetime | None = None

    model_config = ConfigDict(from_attributes=True)

class ChatMessageBase(BaseModel):
    content: str

class ChatMessageCreate(ChatMessageBase):
    pass

class ChatMessage(ChatMessageBase):
    id: uuid.UUID
    session_id: uuid.UUID
    role: str
    source_text: str | None = None
    source_snippets: list[str] | None = None
    created_at: datetime | None = None

    model_config = ConfigDict(from_attributes=True)

class ChatSessionBase(BaseModel):
    user_id: uuid.UUID

class ChatSessionCreate(ChatSessionBase):
    pass

class ChatSession(ChatSessionBase):
    id: uuid.UUID
    created_at: datetime | None = None
    messages: list[ChatMessage] = []

    model_config = ConfigDict(from_attributes=True)

class ChatRequest(BaseModel):
    user_id: uuid.UUID
    session_id: uuid.UUID | None = None
    source_text: str
    query_text: str
    use_skills: bool = False

class ChatResponse(BaseModel):
    answer_text: str
    source_snippets: list[str] | None = None
