from datetime import datetime, timezone
from sqlalchemy.orm import Session
from app import models, schemas, repository


def create_message_service(message: schemas.MessageCreate, db: Session):

    # Validar duplicado
    existing_message = repository.get_message_by_message_id(
        db, message.message_id
    )

    if existing_message:
        raise ValueError("Message already exists")

    # Calcular metadata
    word_count = len(message.content.split())
    character_count = len(message.content)

    # Crear modelo
    new_message = models.Message(
        message_id=message.message_id,
        session_id=message.session_id,
        content=message.content,
        sender=message.sender,
        timestamp=message.timestamp,
        word_count=word_count,
        character_count=character_count,
        processed_at=datetime.now(timezone.utc)
    )

    return repository.create_message(db, new_message)


def get_messages_service(session_id: str, db: Session):
    return repository.get_messages_by_session_id(db, session_id)
