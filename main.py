from fastapi import FastAPI
from app.api.api import router
from app.db.init_db import init_db

app = FastAPI(title="Drowsiness Detection API")

init_db()

app.include_router(router)