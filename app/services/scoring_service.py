"""Service for computing skill-to-keyword match scores."""

import logging

from app.utils.text_utils import normalise_skills

logger = logging.getLogger(__name__)


class ScoringService:
    """Computes overlap between applicant skills and job keywords."""

    def compute(
        self,
        skills: list[str],
        keywords: list[str],
    ) -> tuple[int, list[str]]:
        """Calculate match score and identify missing keywords.

        Args:
            skills: Applicant-provided skill list.
            keywords: Keywords extracted from the job description.

        Returns:
            A tuple of ``(match_score, missing_keywords)`` where
            *match_score* is an integer 0–100 and *missing_keywords*
            lists keywords not covered by the applicant's skills.
        """
        if not keywords:
            logger.info("No keywords to score against; returning perfect score.")
            return 100, []

        normalised_skills = normalise_skills(skills)
        keyword_set = set(keywords)

        matched = keyword_set & normalised_skills
        missing = sorted(keyword_set - normalised_skills)
        score = int((len(matched) / len(keyword_set)) * 100)

        logger.info(
            "Scoring complete: score=%d, matched=%d, missing=%d.",
            score,
            len(matched),
            len(missing),
        )
        return score, missing
