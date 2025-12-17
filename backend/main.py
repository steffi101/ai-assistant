from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from routers import chat
from services.structured import init_database

app = FastAPI(
    title="AI-Powered Conversational Assistant",
    description="RAG-based assistant with memory and semantic search",
    version="1.0.0"
)

# CORS for React frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000", "http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include routers
app.include_router(chat.router)

@app.on_event("startup")
async def startup_event():
    """Initialize database on startup."""
    init_database()

@app.get("/")
async def root():
    return {"message": "AI Assistant API is running", "docs": "/docs"}

@app.get("/health")
async def health_check():
    return {"status": "healthy"}
