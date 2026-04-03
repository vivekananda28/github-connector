from fastapi import APIRouter, HTTPException, Query
from app.github_client import github_get
import httpx

router = APIRouter(prefix="/repos", tags=["Repositories"])


@router.get("/")
async def list_repos(
    username: str = Query(..., description="GitHub username or org name"),
    per_page: int = Query(10, ge=1, le=100, description="Results per page"),
    page: int = Query(1, ge=1, description="Page number"),
):
    """Fetch public repositories for a given GitHub user or organization."""
    try:
        repos = await github_get(
            f"/users/{username}/repos",
            params={"per_page": per_page, "page": page, "sort": "updated"},
        )
        return {
            "username": username,
            "count": len(repos),
            "repositories": [
                {
                    "name": repo["name"],
                    "full_name": repo["full_name"],
                    "description": repo["description"],
                    "language": repo["language"],
                    "stars": repo["stargazers_count"],
                    "forks": repo["forks_count"],
                    "url": repo["html_url"],
                    "created_at": repo["created_at"],
                    "updated_at": repo["updated_at"],
                }
                for repo in repos
            ],
        }
    except httpx.HTTPStatusError as e:
        raise HTTPException(status_code=e.response.status_code, detail=str(e))
    except ValueError as e:
        raise HTTPException(status_code=401, detail=str(e))
