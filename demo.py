from rich.console import Console
from rich.panel import Panel
from agents.reviewer import review_pr
from data.synthetic_prs import FAKE_PRS
import time

console = Console()

def run_demo():
    console.print(Panel("🤖 Code Review Agent Demo", style="bold blue"))
    
    for i, pr in enumerate(FAKE_PRS):
        console.print(f"\n[bold yellow]--- Review #{i+1} for {pr['author']} ---[/]")
        console.print(f"PR: {pr['title']}")
        
        result = review_pr(pr, pr["author"])
        
        console.print(Panel(
            result["review"],
            title=f"Review (Model: {result['model_used']} | Complexity: {result['complexity']})",
            style="green"
        ))
        
        time.sleep(1)
    
    console.print(Panel(
        "✅ Notice how review #2 referenced the SQL injection pattern from review #1.\nThat is Hindsight memory working.",
        style="bold magenta"
    ))

if __name__ == "__main__":
    run_demo()
