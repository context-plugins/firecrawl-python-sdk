from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ResearchRelatedPapersErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ResearchRelatedPapersError:
    def map(self, status_code: int, content: bytes) -> ResearchRelatedPapersErrorBody:
        match status_code:
            case 400 | 401 | 429 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


research_related_papers_error_mapper: Final[ErrorMapper[ResearchRelatedPapersErrorBody]] = _ResearchRelatedPapersError()
