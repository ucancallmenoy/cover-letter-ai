"""API route definitions — thin handlers that delegate to services."""

import logging

from fastapi import APIRouter, Depends

from app.api.dependencies import (
    get_generator_service,
    get_keyword_service,
    get_scoring_service,
)
from app.core.settings import get_settings
from app.models.request import CoverLetterRequest
from app.models.response import CoverLetterResponse, HealthResponse
from app.services.generator_service import GeneratorService
from app.services.keyword_service import KeywordService
from app.services.scoring_service import ScoringService

logger = logging.getLogger(__name__)

router = APIRouter()


@router.get("/health", response_model=HealthResponse, tags=["Health"])
def health_check() -> HealthResponse:
    """Return application health status and version."""
    settings = get_settings()
    return HealthResponse(status="ok", version=settings.app_version)


@router.post("/generate", response_model=CoverLetterResponse, tags=["Generator"])
def generate_cover_letter(
    request: CoverLetterRequest,
    keyword_service: KeywordService = Depends(get_keyword_service),
    scoring_service: ScoringService = Depends(get_scoring_service),
    generator_service: GeneratorService = Depends(get_generator_service),
) -> CoverLetterResponse:
    """Generate a tailored cover letter.

    Steps:
        1. Extract keywords from the job description.
        2. Compute match score between skills and keywords.
        3. Render cover letter from the selected tone template.
        4. Return structured response.
    """
    logger.info(
        "Request received: position=%s, company=%s, tone=%s",
        request.position,
        request.company,
        request.tone,
    )

    keywords = keyword_service.extract(request.job_description)
    match_score, missing_keywords = scoring_service.compute(request.skills, keywords)

    logger.info("Match score: %d | Missing keywords: %s", match_score, missing_keywords)

    cover_letter = generator_service.render(request)

    return CoverLetterResponse(
        cover_letter=cover_letter,
        match_score=match_score,
        missing_keywords=missing_keywords,
    )
