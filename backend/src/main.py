from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from .database import engine, Base
# IMPORTANT: Import models here so the DB engine "sees" them before creating tables
from .models.user import User
from .models.chat import ChatSession, ChatMessage
from .api import users, chat

# Auto-create tables (Hackathon shortcut)
Base.metadata.create_all(bind=engine)

app = FastAPI()

# Add CORS Middleware so Frontend can talk to Backend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"], 
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(users.router, prefix="/api", tags=["users"])
app.include_router(chat.router, prefix="/api", tags=["chat"])

@app.get("/")
def read_root():
    return {"Hello": "World"}
