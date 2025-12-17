from pydantic import BaseModel
from typing import Optional, List
from datetime import datetime

class ChatMessage(BaseModel):
    role: str
    content: str
    timestamp: Optional[datetime] = None

class ChatRequest(BaseModel):
    user_id: str
    message: str
    session_id: Optional[str] = None

class ChatResponse(BaseModel):
    response: str
    session_id: str
    sources: Optional[List[str]] = None
    latency_ms: float

class UserMemory(BaseModel):
    user_id: str
    key: str
    value: str
    created_at: datetime
    updated_at: datetime

class Document(BaseModel):
    id: str
    content: str
    metadata: Optional[dict] = None
