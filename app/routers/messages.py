from typing import List
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app import schemas, services
from app.database import get_db

router = APIRouter(
    prefix="/api/messages",
    tags=["Messages"]
)


@router.post("/", response_model=schemas.MessageResponse)
def create_message(
    message: schemas.MessageCreate,
    db: Session = Depends(get_db)
):
    try:
        return services.create_message_service(message, db)
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))


@router.get("/{session_id}", response_model=List[schemas.MessageResponse])
def get_messages(
    session_id: str,
    db: Session = Depends(get_db)
):
    messages = services.get_messages_service(session_id, db)

    if not messages:
        raise HTTPException(
            status_code=404,
            detail="No messages found for this session"
        )

    return messages