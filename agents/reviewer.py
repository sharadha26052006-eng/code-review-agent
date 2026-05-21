import os
from groq import Groq
from dotenv import load_dotenv
from agents.memory import recall_developer_history, save_developer_memory
from agents.router import classify_pr_complexity, get_model_for_review

load_dotenv()

client = Groq(api_key=os.getenv("GROQ_API_KEY"))

def review_pr(pr_data: dict, developer: str) -> dict:
    
    # 1. Recall developer history from memory
    history = recall_developer_history(developer)
    
    # 2. Classify complexity → router picks model
    complexity = classify_pr_complexity(pr_data)
    model = get_model_for_review(complexity)
    
    # 3. Build prompt with memory context
    prompt = f"""
You are an expert code reviewer. You know this developer well:

DEVELOPER HISTORY:
{history}

Now review this PR:
Title: {pr_data['title']}
Files changed: {[f['filename'] for f in pr_data['files']]}

Code diff:
{pr_data['files'][0]['patch'][:2000]}

Give specific, personalized feedback based on their history.
Flag patterns you have seen before. Be direct and constructive.
End with: LEARNED: [one thing to remember about this developer]
"""

    # 4. Generate review
    response = client.chat.completions.create(
        model=model,
        messages=[{"role": "user", "content": prompt}]
    )
    
    review_text = response.choices[0].message.content
    
    # 5. Extract and save memory
    if "LEARNED:" in review_text:
        learned = review_text.split("LEARNED:")[-1].strip()
        save_developer_memory(developer, learned)
    
    return {
        "review": review_text,
        "model_used": model,
        "complexity": complexity,
        "developer": developer
    }