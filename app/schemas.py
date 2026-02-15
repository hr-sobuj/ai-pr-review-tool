from pydantic import BaseModel, Field
from typing import List, Optional


class ReviewRequest(BaseModel):
    repo_path: str = Field(
        ...,
        description="Absolute path of the local git repository inside Docker container.",
        example="/workspace/sample-repo"
    )

    folder: str = Field(
        ...,
        description="Specific folder inside the repository to analyze.",
        example="app"
    )

    base_branch: str = Field(
        ...,
        description="Base branch for comparison (usually main or develop).",
        example="main"
    )

    compare_branch: str = Field(
        ...,
        description="Feature branch that contains new changes.",
        example="feature/add-auth-middleware"
    )

    pr_description: str = Field(
        ...,
        description="Detailed PR description written by the developer explaining changes.",
        example="This PR introduces JWT-based authentication middleware to secure internal APIs."
    )

    business_requirements: str = Field(
        ...,
        description="Business context and functional requirements behind the PR.",
        example="All internal APIs must be secured with token-based authentication before Q4 release."
    )

    ultimate_goal: str = Field(
        ...,
        description="Final architectural or product-level goal of this PR.",
        example="Ensure scalable, secure, and maintainable authentication architecture."
    )

    custom_rules: Optional[List[str]] = Field(
        default=[],
        description="Optional custom review rules that must be enforced in addition to default rules.",
        example=[
            "Avoid blocking IO inside async functions",
            "Follow clean architecture layering strictly",
            "No direct DB calls inside controller layer"
        ]
    )
