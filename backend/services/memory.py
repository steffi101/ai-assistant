import json
import os
from datetime import datetime
from typing import Optional
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
MEMORY_FILE = str(BASE_DIR / "data" / "user_memories.json")

def _load_memories() -> dict:
    """Load memories from JSON file."""
    if os.path.exists(MEMORY_FILE):
        with open(MEMORY_FILE, "r") as f:
            return json.load(f)
    return {}

def _save_memories(memories: dict) -> None:
    """Save memories to JSON file."""
    os.makedirs(os.path.dirname(MEMORY_FILE), exist_ok=True)
    with open(MEMORY_FILE, "w") as f:
        json.dump(memories, f, indent=2, default=str)

def store_memory(user_id: str, key: str, value: str) -> None:
    """Store a memory for a user."""
    memories = _load_memories()
    
    if user_id not in memories:
        memories[user_id] = {}
    
    memories[user_id][key] = {
        "value": value,
        "created_at": memories[user_id].get(key, {}).get("created_at", datetime.now().isoformat()),
        "updated_at": datetime.now().isoformat()
    }
    
    _save_memories(memories)

def get_memory(user_id: str, key: str) -> Optional[str]:
    """Retrieve a specific memory for a user."""
    memories = _load_memories()
    if user_id in memories and key in memories[user_id]:
        return memories[user_id][key]["value"]
    return None

def get_all_memories(user_id: str) -> dict:
    """Get all memories for a user."""
    memories = _load_memories()
    return memories.get(user_id, {})

def delete_memory(user_id: str, key: str) -> bool:
    """Delete a specific memory."""
    memories = _load_memories()
    if user_id in memories and key in memories[user_id]:
        del memories[user_id][key]
        _save_memories(memories)
        return True
    return False

def format_memories_for_context(user_id: str) -> str:
    """Format user memories as context string for LLM."""
    memories = get_all_memories(user_id)
    if not memories:
        return ""
    
    context_parts = ["User preferences and history:"]
    for key, data in memories.items():
        context_parts.append(f"- {key}: {data['value']}")
    
    return "\n".join(context_parts)
