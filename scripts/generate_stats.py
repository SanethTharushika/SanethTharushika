
import json
from pathlib import Path
from urllib.request import Request, urlopen

USERNAME = "SanethTharushika"

ROOT_DIR = Path(__file__).resolve().parent.parent
OUTPUT_DIR = ROOT_DIR / "pins"
OUTPUT_FILE = OUTPUT_DIR / "stats.json"


def github_request(url):
    request = Request(
        url,
        headers={
            "Accept": "application/vnd.github+json",
            "User-Agent": "Saneth-GitHub-Profile"
        }
    )

    with urlopen(request, timeout=20) as response:
        return json.loads(response.read().decode("utf-8"))


def generate_stats():
    print("Fetching GitHub profile information...")

    # Fetch user information
    user = github_request(
        f"https://api.github.com/users/{USERNAME}"
    )

    # Fetch all public repositories
    repositories = []
    page = 1

    while True:
        url = (
            f"https://api.github.com/users/{USERNAME}/repos"
            f"?per_page=100&page={page}&type=owner"
        )

        page_repositories = github_request(url)

        if not page_repositories:
            break

        repositories.extend(page_repositories)
        page += 1

    # Calculate total stars
    total_stars = sum(
        repo["stargazers_count"]
        for repo in repositories
    )

    stats = {
        "username": USERNAME,
        "repositories": user["public_repos"],
        "stars": total_stars,
        "followers": user["followers"],
        "following": user["following"]
    }

    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

    OUTPUT_FILE.write_text(
        json.dumps(stats, indent=4),
        encoding="utf-8"
    )

    print("\nGitHub statistics generated successfully!")
    print(json.dumps(stats, indent=4))


if __name__ == "__main__":
    generate_stats()
