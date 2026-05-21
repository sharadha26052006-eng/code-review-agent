import os
from dotenv import load_dotenv

load_dotenv()

# Simple memory store (dictionary) to simulate Hindsight
developer_memory = {}

def save_developer_memory(developer: str, review_summary: str):
    """Save what we learned about this developer after a review."""
    if developer not in developer_memory:
        developer_memory[developer] = []
    developer_memory[developer].append(review_summary)
    print(f"[Memory] Saved insight for {developer}")

def recall_developer_history(developer: str) -> str:
    """Recall everything we know about this developer."""
    if developer not in developer_memory or not developer_memory[developer]:
        return "No history yet — this is the first review for this developer."
    
    memories = developer_memory[developer]
    return "\n".join([f"- {m}" for m in memories])
