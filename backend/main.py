from fastapi import FastAPI
from google_service import ask_ai

app = FastAPI(
    title="Text-to-SQL AI",
    description="AI-powered Natural Language to SQL system",
    version="1.0.0"
)


@app.get("/")
def home():
    return {
        "message": "Text-to-SQL AI API is running!"
    }


@app.get("/ask")
def ask_question(question: str):

    answer = ask_ai(question)

    return {
        "question": question,
        "answer": answer
    }
