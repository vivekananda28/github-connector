from fastapi import APIRouter, HTTPException, Path
from app.github_client import github_post
from app.schemas import CreatePullRequestRequest
import httpx

router = APIRouter(prefix="/pull-requests", tags=["Pull Requests"])


@router.post("/{owner}/{repo}")
async def create_pull_request(
    body: CreatePullRequestRequest,
    owner: str = Path(..., description="Repository owner"),
    repo: str = Path(..., description="Repository name"),
):
    """Create a new pull request in a GitHub repository (Bonus feature)."""
    try:
        payload = {
            "title": body.title,
            "head": body.head,
            "base": body.base,
        }
        if body.body:
            payload["body"] = body.body

        pr = await github_post(f"/repos/{owner}/{repo}/pulls", payload)
        return {
            "message": "Pull request created successfully",
            "pull_request": {
                "number": pr["number"],
                "title": pr["title"],
                "url": pr["html_url"],
                "state": pr["state"],
            },
        }
    except httpx.HTTPStatusError as e:
        raise HTTPException(status_code=e.response.status_code, detail=str(e))
    except ValueError as e:
        raise HTTPException(status_code=401, detail=str(e))
