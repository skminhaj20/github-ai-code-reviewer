from fastapi import FastAPI
from app.routes import review
from app.routes import repository
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI(
    title="GitHub AI Code Reviewer",
    description="An AI-powered code review platform",
    version="1.0.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/")
def home():
    return {
        "message": "Welcome to GitHub AI Code Reviewer!",
        "status": "Application is running"
    }


app.include_router(review.router)
app.include_router(repository.router)