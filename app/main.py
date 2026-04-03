from fastapi import FastAPI
from app.routers import repos, issues, commits, pull_requests

app = FastAPI(
    title="GitHub Cloud Connector",
    description="A simple cloud connector to GitHub that authenticates and performs API actions like fetching repos, managing issues, listing commits, and creating pull requests.",
    version="1.0.0",
)

app.include_router(repos.router)
app.include_router(issues.router)
app.include_router(commits.router)
app.include_router(pull_requests.router)


@app.get("/", tags=["Health"])
async def root():
    """Health check endpoint."""
    return {
        "message": "GitHub Cloud Connector is running",
        "docs": "/docs",
        "version": "1.0.0",
    }
