from pydantic import BaseModel
from typing import Optional


class ChatRequest(BaseModel):
    message: str
    session_id: Optional[str] = None


class LeadInfo(BaseModel):
    name: str
    email: str
    requirement: str


class ChatResponse(BaseModel):
    reply: str
    lead: Optional[LeadInfo] = None
