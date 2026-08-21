from __future__ import annotations

import json
import logging
import re
from pathlib import Path
from typing import Any

logger = logging.getLogger(__name__)

DEFAULT_SUBJECT_FOLDER = (
    Path(__file__).resolve().parent.parent / "subject_knowledge"
)


class SubjectKnowledge:
    """
    Loads subject knowledge from JSON files and performs
    keyword-based searches with in-memory caching.
    """

    def __init__(self, folder: Path | str = DEFAULT_SUBJECT_FOLDER) -> None:
        self.folder = Path(folder)
        self.cache: dict[str, list[dict[str, Any]]] = {}

    def _validate_subject(self, subject: str) -> str:
        """
        Prevent path traversal by allowing only the filename.
        """
        return Path(subject).name

    def load(self, subject: str) -> list[dict[str, Any]]:
        """
        Load knowledge records for a subject.

        Results are cached after the first successful load.
        """

        subject = self._validate_subject(subject)

        if subject in self.cache:
            return self.cache[subject]

        filename = self.folder / f"{subject}.json"

        if not filename.exists():
            logger.warning("Knowledge file not found: %s", filename)
            self.cache[subject] = []
            return []

        try:
            with filename.open("r", encoding="utf-8") as file:
                data = json.load(file)

            if not isinstance(data, list):
                logger.warning(
                    "Expected list in %s but found %s",
                    filename,
                    type(data).__name__,
                )
                data = []

        except json.JSONDecodeError:
            logger.exception("Invalid JSON in %s", filename)
            data = []

        except OSError:
            logger.exception("Unable to read %s", filename)
            data = []

        self.cache[subject] = data
        return data

    def search(self, subject: str, question: str) -> str | None:
        """
        Return the first matching answer for the supplied question.
        """

        question = question.lower()

        for record in self.load(subject):

            keywords = record.get("keywords", [])
            answer = record.get("answer")

            if not isinstance(keywords, list):
                continue

            for keyword in keywords:

                if not isinstance(keyword, str):
                    continue

                pattern = rf"\b{re.escape(keyword.lower())}\b"

                if re.search(pattern, question):
                    return answer

        return None

    def clear_cache(self) -> None:
        """
        Clear all cached subject data.
        """
        self.cache.clear()

    def reload(self, subject: str) -> list[dict[str, Any]]:
        """
        Force a subject to be reloaded from disk.
        """
        subject = self._validate_subject(subject)
        self.cache.pop(subject, None)
        return self.load(subject)


subject_knowledge = SubjectKnowledge()