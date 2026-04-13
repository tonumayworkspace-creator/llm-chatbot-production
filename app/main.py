from fastapi import FastAPI
from app.api.chat import router as chat_router

app = FastAPI(
    title="LLM Chatbot API",
    description="Production-ready LLM chatbot with memory",
    version="1.0.0"
)

app.include_router(chat_router)


@app.get("/")
def root():
    return {"message": "LLM Chatbot API is running"}