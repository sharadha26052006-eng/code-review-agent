import os
from dotenv import load_dotenv

load_dotenv()

def classify_pr_complexity(pr_data: dict) -> str:
    """Classify PR as simple or complex based on lines changed."""
    total_changes = pr_data["additions"] + pr_data["deletions"]
    if total_changes < 100:
        return "simple"
    return "complex"

def get_model_for_review(complexity: str) -> str:
    """Route to cheap model for simple PRs, powerful for complex."""
    if complexity == "simple":
        # Small PR — use fast cheap model
        model = "llama-3.1-8b-instant"
        print(f"[Router] Simple PR → using fast model: {model}")
    else:
        # Large PR — use powerful model
        model = "llama-3.3-70b-versatile"
        print(f"[Router] Complex PR → using powerful model: {model}")
    
    return model 
