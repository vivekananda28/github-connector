from fastapi import APIRouter, HTTPException, Path, Query
from app.github_client import github_get
import httpx

router = APIRouter(prefix="/commits", tags=["Commits"])


@router.get("/{owner}/{repo}")
async def list_commits(
    owner: str = Path(..., description="Repository owner"),
    repo: str = Path(..., description="Repository name"),
    per_page: int = Query(10, ge=1, le=100, description="Results per page"),
    page: int = Query(1, ge=1, description="Page number"),
):
    """Fetch commits from a GitHub repository."""
    try:
        commits = await github_get(
            f"/repos/{owner}/{repo}/commits",
            params={"per_page": per_page, "page": page},
        )
        return {
            "owner": owner,
            "repo": repo,
            "count": len(commits),
            "commits": [
                {
                    "sha": commit["sha"][:7],
                    "message": commit["commit"]["message"],
                    "author": commit["commit"]["author"]["name"],
                    "date": commit["commit"]["author"]["date"],
                    "url": commit["html_url"],
                }
                for commit in commits
            ],
        }
    except httpx.HTTPStatusError as e:
        raise HTTPException(status_code=e.response.status_code, detail=str(e))
    except ValueError as e:
        raise HTTPException(status_code=401, detail=str(e))
