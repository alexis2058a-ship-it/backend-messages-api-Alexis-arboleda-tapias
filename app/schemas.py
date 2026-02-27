from datetime import datetime
from pydantic import BaseModel, ConfigDict


class MessageCreate(BaseModel):
    message_id: str
    session_id: str
    content: str
    timestamp: datetime
    sender: str


class MessageResponse(BaseModel):
    id: int
    message_id: str
    session_id: str
    content: str
    sender: str
    timestamp: datetime
    word_count: int
    character_count: int
    processed_at: datetime

    model_config = ConfigDict(from_attributes=True)
