"""Pydantic request schemas for the Cover Letter AI API."""

from typing import Optional

from pydantic import BaseModel, EmailStr, Field


class CoverLetterRequest(BaseModel):
    """Schema for the POST /generate request body.

    Attributes:
        full_name: Applicant's full legal name.
        email: Applicant's contact email.
        position: Target job title.
        company: Target company name.
        years_experience: Total years of relevant experience.
        skills: List of applicant skills / competencies.
        achievement: A standout professional achievement.
        job_description: Optional raw job-description text for keyword analysis.
        tone: Desired tone of the cover letter.
    """

    full_name: str = Field(..., min_length=1, max_length=200, examples=["Jane Doe"])
    email: EmailStr = Field(..., examples=["jane.doe@example.com"])
    position: str = Field(..., min_length=1, max_length=200, examples=["Senior Backend Engineer"])
    company: str = Field(..., min_length=1, max_length=200, examples=["Acme Corp"])
    years_experience: int = Field(..., ge=0, le=60, examples=[5])
    skills: list[str] = Field(..., min_length=1, examples=[["Python", "FastAPI", "Docker"]])
    achievement: str = Field(..., min_length=1, max_length=2000, examples=["Led migration to microservices reducing latency by 40%."])
    job_description: Optional[str] = Field(default=None, max_length=10000, examples=["We are looking for a Python developer..."]) 
    tone: str = Field(default="professional", examples=["professional"])
