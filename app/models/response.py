"""Pydantic response schemas for the Cover Letter AI API."""

from pydantic import BaseModel, Field


class CoverLetterResponse(BaseModel):
    """Schema for the POST /generate response body.

    Attributes:
        cover_letter: The rendered cover letter text.
        match_score: Percentage overlap between skills and job keywords (0-100).
        missing_keywords: Keywords present in the job description but absent from skills.
    """

    cover_letter: str = Field(..., examples=["Dear Hiring Manager..."])
    match_score: int = Field(..., ge=0, le=100, examples=[75])
    missing_keywords: list[str] = Field(default_factory=list, examples=[["Kubernetes", "Terraform"]])


class HealthResponse(BaseModel):
    """Schema for the GET /health response body."""

    status: str = Field(..., examples=["ok"])
    version: str = Field(..., examples=["1.0.0"])
