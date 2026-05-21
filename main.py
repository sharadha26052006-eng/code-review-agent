from dotenv import load_dotenv
from tools.github_tool import fetch_pr_diff
from agents.reviewer import review_pr

load_dotenv()

def main():
    print("=== Code Review Agent ===")
    print("1. Run demo with fake PRs")
    print("2. Review a real GitHub PR")
    
    choice = input("\nEnter choice (1 or 2): ")
    
    if choice == "1":
        # Run demo with synthetic data
        from demo import run_demo
        run_demo()
    
    elif choice == "2":
        # Review a real GitHub PR
        repo_name = input("Enter repo name (e.g. torvalds/linux): ")
        pr_number = int(input("Enter PR number: "))
        developer = input("Enter developer username: ")
        
        print("\nFetching PR from GitHub...")
        pr_data = fetch_pr_diff(repo_name, pr_number)
        
        print("Reviewing PR...")
        result = review_pr(pr_data, developer)
        
        print("\n=== REVIEW ===")
        print(result["review"])
        print(f"\nModel used: {result['model_used']}")
        print(f"Complexity: {result['complexity']}")
    
    else:
        print("Invalid choice!")

if __name__ == "__main__":
    main()
