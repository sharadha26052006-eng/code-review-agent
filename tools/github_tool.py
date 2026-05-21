from github import Github
from dotenv import load_dotenv
import os

load_dotenv()

def fetch_pr_diff(repo_name: str, pr_number: int) -> dict:
    """Fetch PR details and code diff from GitHub."""
    
    g = Github(os.getenv("GITHUB_TOKEN"))
    repo = g.get_repo(repo_name)
    pr = repo.get_pull(pr_number)
    
    files = []
    for f in pr.get_files():
        files.append({
            "filename": f.filename,
            "patch": f.patch if f.patch else "Binary file",
            "additions": f.additions,
            "deletions": f.deletions
        })
    
    return {
        "title": pr.title,
        "author": pr.user.login,
        "files": files,
        "additions": pr.additions,
        "deletions": pr.deletions
    }
