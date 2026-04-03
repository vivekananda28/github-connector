from pydantic import BaseModel, Field
from typing import Optional


class CreateIssueRequest(BaseModel):
    title: str = Field(..., min_length=1, description="Title of the issue")
    body: Optional[str] = Field(None, description="Body/description of the issue")
    labels: Optional[list[str]] = Field(None, description="List of label names")


class CreatePullRequestRequest(BaseModel):
    title: str = Field(..., min_length=1, description="Title of the pull request")
    head: str = Field(..., description="Branch containing changes")
    base: str = Field(..., description="Branch to merge into")
    body: Optional[str] = Field(None, description="Description of the pull request")
