from fastapi import FastAPI
from .database import engine
from . import models
from .routers import messages

models.Base.metadata.create_all(bind=engine)

app = FastAPI()

app.include_router(messages.router)


@app.get("/")
def read_root():
    return {"message": "API funcionando correctamente"}