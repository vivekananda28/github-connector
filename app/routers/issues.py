from fastapi import APIRouter, HTTPException, Path, Query
from app.github_client import github_get, github_post
from app.schemas import CreateIssueRequest
import httpx

router = APIRouter(prefix="/issues", tags=["Issues"])


@router.get("/{owner}/{repo}")
async def list_issues(
    owner: str = Path(..., description="Repository owner"),
    repo: str = Path(..., description="Repository name"),
    state: str = Query("open", description="Filter by state: open, closed, all"),
    per_page: int = Query(10, ge=1, le=100, description="Results per page"),
    page: int = Query(1, ge=1, description="Page number"),
):
    """List issues from a GitHub repository."""
    try:
        issues = await github_get(
            f"/repos/{owner}/{repo}/issues",
            params={"state": state, "per_page": per_page, "page": page},
        )
        return {
            "owner": owner,
            "repo": repo,
            "count": len(issues),
            "issues": [
                {
                    "number": issue["number"],
                    "title": issue["title"],
                    "state": issue["state"],
                    "author": issue["user"]["login"],
                    "labels": [label["name"] for label in issue["labels"]],
                    "created_at": issue["created_at"],
                    "url": issue["html_url"],
                }
                for issue in issues
            ],
        }
    except httpx.HTTPStatusError as e:
        raise HTTPException(status_code=e.response.status_code, detail=str(e))
    except ValueError as e:
        raise HTTPException(status_code=401, detail=str(e))


@router.post("/{owner}/{repo}")
async def create_issue(
    body: CreateIssueRequest,
    owner: str = Path(..., description="Repository owner"),
    repo: str = Path(..., description="Repository name"),
):
    """Create a new issue in a GitHub repository."""
    try:
        payload = {"title": body.title}
        if body.body:
            payload["body"] = body.body
        if body.labels:
            payload["labels"] = body.labels

        issue = await github_post(f"/repos/{owner}/{repo}/issues", payload)
        return {
            "message": "Issue created successfully",
            "issue": {
                "number": issue["number"],
                "title": issue["title"],
                "url": issue["html_url"],
                "state": issue["state"],
            },
        }
    except httpx.HTTPStatusError as e:
        raise HTTPException(status_code=e.response.status_code, detail=str(e))
    except ValueError as e:
        raise HTTPException(status_code=401, detail=str(e))
