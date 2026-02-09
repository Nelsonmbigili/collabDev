"""
Repository Mining Script

This script mines GitHub repository data using the GitHub API.

Usage:
    python mine_repo.py <owner> <repo>

Example:
    python mine_repo.py psf requests
"""

import sys
import os
from dotenv import load_dotenv
from github import Github
from github import Auth

# Load environment variables from .env file
load_dotenv()


def mine_repository(owner: str, repo: str) -> None:
    """
    Mine repository statistics from GitHub.

    Args:
        owner: Repository owner (e.g., 'psf')
        repo: Repository name (e.g., 'requests')
    """
    # Get GitHub token from environment
    token = os.getenv("GITHUB_TOKEN")
    if not token:
        print("Error: GITHUB_TOKEN not found in .env file")
        print("Please create a .env file with your GitHub token:")
        print("GITHUB_TOKEN=your_token_here")
        sys.exit(1)


    # TODO: Initialize GitHub API client here
    # Hint: Use PyGithub library
    auth = Auth.Token(token)
    g = Github(auth=auth)
    repository = g.get_repo(f"{owner}/{repo}")


    print(f"\n{'=' * 60}")
    print(f"REPOSITORY MINING RESULTS: {owner}/{repo}")
    print(f"{'=' * 60}\n")

    # 1. Open Pull Requests
    open_prs = repository.get_pulls(state="open").totalCount

    # 2. Closed Pull Requests (includes merged)
    closed_prs = repository.get_pulls(state="closed").totalCount

    # 3. Merged Pull Requests
    merged_prs = sum(1 for pr in repository.get_pulls(state="closed") if pr.merged_at is not None)

    # 4. Total Issues (includes PRs)
    total_issues = repository.get_issues(state="all").totalCount

    # 5. Contributors
    contributors = repository.get_contributors().totalCount

    # 6. Total Commits
    commits = repository.get_commits().totalCount

    print("Repository Statistics:")
    print(f"- Open Pull Requests: {open_prs}")
    print(f"- Closed Pull Requests: {closed_prs}")
    print(f"- Merged Pull Requests: {merged_prs}")
    print(f"- Total Issues: {total_issues}")
    print(f"- Contributors: {contributors}")
    print(f"- Total Commits: {commits}")

    print(f"\n{'=' * 60}\n")

def main():
    """Main entry point for the script."""
    if len(sys.argv) != 3:
        print("Usage: python mine_repo.py <owner> <repo>")
        print("Example: python mine_repo.py psf requests")
        sys.exit(1)

    owner = sys.argv[1]

    repo = sys.argv[2]

    mine_repository(owner, repo)


if __name__ == "__main__":
    main()
