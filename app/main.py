from fastapi import FastAPI
from app.models import Document

from app.router import router

app = FastAPI(
    title="Поисковик по текстам",
    version="1.0.0" 
)

app.include_router(router)