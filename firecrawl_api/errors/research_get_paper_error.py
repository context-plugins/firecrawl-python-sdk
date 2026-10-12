from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ResearchGetPaperErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ResearchGetPaperError:
    def map(self, status_code: int, content: bytes) -> ResearchGetPaperErrorBody:
        match status_code:
            case 400 | 401 | 404 | 429 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


research_get_paper_error_mapper: Final[ErrorMapper[ResearchGetPaperErrorBody]] = _ResearchGetPaperError()
