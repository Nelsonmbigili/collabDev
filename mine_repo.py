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

    print(f"\n{'=' * 60}")
    print(f"REPOSITORY MINING RESULTS: {owner}/{repo}")
    print(f"{'=' * 60}\n")

    # TODO: Extract and display repository statistics
    # You need to implement the following:
    # 1. Count open Pull Requests
    # 2. Count closed Pull Requests (total closed, including merged)
    # 3. Count merged Pull Requests (subset of closed)
    # 4. Count total Issues
    # 5. Count Contributors
    # 6. Count total Commits

    print("Repository Statistics:")
    print("- Open Pull Requests: [TODO]")
    print("- Closed Pull Requests: [TODO]")
    print("- Merged Pull Requests: [TODO]")
    print("- Total Issues: [TODO]")
    print("- Contributors: [TODO]")
    print("- Total Commits: [TODO]")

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
