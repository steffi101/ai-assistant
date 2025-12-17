import uuid
import time
from fastapi import APIRouter, HTTPException

from models.schemas import ChatRequest, ChatResponse
from services.llm import generate_response
from services.retrieval import search_documents
from services.memory import format_memories_for_context, store_memory
from services.structured import save_message, get_conversation_history, init_database

router = APIRouter(prefix="/chat", tags=["chat"])

@router.post("/", response_model=ChatResponse)
async def chat(request: ChatRequest):
    """
    Main chat endpoint with RAG and memory.
    """
    start_time = time.time()
    
    # Generate session ID if not provided
    session_id = request.session_id or str(uuid.uuid4())
    
    # Get conversation history
    history = get_conversation_history(session_id)
    
    # Search for relevant documents
    retrieved_docs = search_documents(request.message, n_results=3)
    doc_context = "\n\n".join([doc["content"] for doc in retrieved_docs])
    
    # Get user memories
    memory_context = format_memories_for_context(request.user_id)
    
    # Combine context
    full_context = ""
    if doc_context:
        full_context += f"Retrieved information:\n{doc_context}\n\n"
    if memory_context:
        full_context += f"{memory_context}\n\n"
    
    # Build messages for LLM
    messages = history + [{"role": "user", "content": request.message}]
    
    # Generate response
    response_text, llm_latency = await generate_response(messages, full_context)
    
    # Save messages to database
    save_message(session_id, request.user_id, "user", request.message)
    save_message(session_id, request.user_id, "assistant", response_text)
    
    # Extract sources
    sources = [doc["id"] for doc in retrieved_docs] if retrieved_docs else None
    
    total_latency = (time.time() - start_time) * 1000
    
    return ChatResponse(
        response=response_text,
        session_id=session_id,
        sources=sources,
        latency_ms=round(total_latency, 2)
    )

@router.post("/memory")
async def update_memory(user_id: str, key: str, value: str):
    """Store a user preference or memory."""
    store_memory(user_id, key, value)
    return {"status": "success", "message": f"Stored {key} for user {user_id}"}
