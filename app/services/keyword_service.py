"""Service for extracting keywords from job descriptions."""

import logging
from typing import Optional

from app.core.settings import Settings
from app.utils.text_utils import extract_keywords

logger = logging.getLogger(__name__)


class KeywordService:
    """Extracts and returns ranked keywords from raw text.

    Attributes:
        _top_n: Maximum number of keywords to return.
    """

    def __init__(self, settings: Settings) -> None:
        self._top_n: int = settings.top_n_keywords

    def extract(self, job_description: Optional[str]) -> list[str]:
        """Extract top keywords from a job description.

        Args:
            job_description: Raw job-description text, or ``None``.

        Returns:
            A list of the most frequent meaningful keywords, or an empty
            list when no description is provided.
        """
        if not job_description:
            logger.info("No job description provided; skipping keyword extraction.")
            return []

        keywords = extract_keywords(job_description, top_n=self._top_n)
        logger.info("Extracted %d keywords from job description.", len(keywords))
        return keywords
