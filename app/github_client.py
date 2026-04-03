import httpx
from app.config import GITHUB_TOKEN, GITHUB_API_BASE


def get_headers():
    """Build authorization headers for GitHub API requests."""
    if not GITHUB_TOKEN or GITHUB_TOKEN == "your_github_personal_access_token_here":
        raise ValueError("GitHub token is not configured. Set GITHUB_TOKEN in your .env file.")
    return {
        "Authorization": f"Bearer {GITHUB_TOKEN}",
        "Accept": "application/vnd.github+json",
        "X-GitHub-Api-Version": "2022-11-28",
    }


async def github_get(endpoint: str, params: dict = None):
    """Make a GET request to the GitHub API."""
    url = f"{GITHUB_API_BASE}{endpoint}"
    async with httpx.AsyncClient() as client:
        response = await client.get(url, headers=get_headers(), params=params)
        response.raise_for_status()
        return response.json()


async def github_post(endpoint: str, json_data: dict):
    """Make a POST request to the GitHub API."""
    url = f"{GITHUB_API_BASE}{endpoint}"
    async with httpx.AsyncClient() as client:
        response = await client.post(url, headers=get_headers(), json=json_data)
        response.raise_for_status()
        return response.json()
