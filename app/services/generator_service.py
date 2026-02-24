"""Service for generating cover letters via Jinja2 templates."""

import logging
from pathlib import Path

from jinja2 import Environment, FileSystemLoader, TemplateNotFound

from app.core.exceptions import InvalidToneException, TemplateNotFoundException
from app.core.settings import Settings
from app.models.request import CoverLetterRequest

logger = logging.getLogger(__name__)

_ALLOWED_TONES: frozenset[str] = frozenset({"professional", "confident", "minimalist"})


class GeneratorService:
    """Loads a Jinja2 template by tone and renders a cover letter.

    Attributes:
        _env: Jinja2 template environment.
        _templates_dir: Resolved path to the templates directory.
    """

    def __init__(self, settings: Settings) -> None:
        self._templates_dir = Path(settings.templates_dir)
        self._env = Environment(
            loader=FileSystemLoader(str(self._templates_dir)),
            autoescape=False,
            keep_trailing_newline=True,
        )

    def render(self, request: CoverLetterRequest) -> str:
        """Render a cover letter from a template and request data.

        Args:
            request: Validated request model.

        Returns:
            The rendered cover letter as a string.

        Raises:
            InvalidToneException: If the tone is not in the allowed set.
            TemplateNotFoundException: If the template file does not exist.
        """
        tone = request.tone.strip().lower()

        if tone not in _ALLOWED_TONES:
            logger.error("Invalid tone requested: %s", tone)
            raise InvalidToneException(tone)

        template_file = f"{tone}.txt"
        template_path = self._templates_dir / template_file

        if not template_path.is_file():
            logger.error("Template file missing: %s", template_path)
            raise TemplateNotFoundException(tone)

        try:
            template = self._env.get_template(template_file)
        except TemplateNotFound as exc:
            logger.error("Jinja2 could not locate template: %s", exc)
            raise TemplateNotFoundException(tone) from exc

        rendered = template.render(
            full_name=request.full_name,
            email=request.email,
            position=request.position,
            company=request.company,
            years_experience=request.years_experience,
            skills=", ".join(request.skills),
            achievement=request.achievement,
        )

        logger.info("Cover letter rendered using '%s' template.", tone)
        return rendered
