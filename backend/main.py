from fastapi import FastAPI
from backend.api.chat import router

app = FastAPI()
app.include_router(router)
