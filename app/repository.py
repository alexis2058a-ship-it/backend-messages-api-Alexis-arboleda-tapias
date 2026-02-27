from sqlalchemy.orm import Session
from app import models


def get_message_by_message_id(db: Session, message_id: str):
    return db.query(models.Message).filter(
        models.Message.message_id == message_id
    ).first()


def create_message(db: Session, message: models.Message):
    db.add(message)
    db.commit()
    db.refresh(message)
    return message


def get_messages_by_session_id(db: Session, session_id: str):
    return db.query(models.Message).filter(
        models.Message.session_id == session_id
    ).all()
