# 🤖 Code Review Agent

An AI-powered code review agent that remembers each developer's 
patterns and gets smarter over time.

## 🧠 What It Does
- Reviews code from GitHub PRs automatically
- Remembers each developer's past mistakes and patterns
- Gets more personalized with every review
- Routes simple PRs to fast models, complex PRs to powerful models
- Reduces repetitive mistakes by learning developer history

## 🏆 Demo
Review #1 → Generic feedback (no history)
Review #2 → Personalized feedback (remembers SQL injection pattern)

## 🛠️ Tech Stack
- **Groq** — Free LLM API (llama-3.1-8b, llama-3.3-70b)
- **Python** — Core language
- **PyGithub** — Fetch real GitHub PRs
- **Rich** — Beautiful terminal output

## 🚀 How To Run

### 1. Clone the repo
git clone https://github.com/yourusername/code-review-agent.git
cd code-review-agent

### 2. Install dependencies
pip install cascadeflow pydantic-ai PyGithub python-dotenv rich groq

### 3. Add your API keys
Create a .env file:
GROQ_API_KEY=your_groq_key
GITHUB_TOKEN=your_github_token

### 4. Run the demo
python demo.py

## 📁 Project Structure
code-review-agent/
├── agents/
│   ├── reviewer.py   # Core r