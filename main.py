from fastapi import FastAPI
from app.api.lega_adv_endpoint import router as legal_router

app = FastAPI(title="Legal Advisor Chatbot API")

app.include_router(legal_router, prefix="/api")
