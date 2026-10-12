from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ResearchSearchPapersErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ResearchSearchPapersError:
    def map(self, status_code: int, content: bytes) -> ResearchSearchPapersErrorBody:
        match status_code:
            case 400 | 401 | 429 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


research_search_papers_error_mapper: Final[ErrorMapper[ResearchSearchPapersErrorBody]] = _ResearchSearchPapersError()
