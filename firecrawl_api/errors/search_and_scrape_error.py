from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.search408_error1 import Search408Error1
from ..models.search500_error1 import Search500Error1

SearchAndScrapeErrorBody: TypeAlias = Search408Error1 | Search500Error1 | RawError


@dataclass(frozen=True, slots=True)
class _SearchAndScrapeError:
    def map(self, status_code: int, content: bytes) -> SearchAndScrapeErrorBody:
        match status_code:
            case 408:
                return decode_json[Search408Error1](content)
            case 500:
                return decode_json[Search500Error1](content)
            case _:
                return RawError(status_code, content)


search_and_scrape_error_mapper: Final[ErrorMapper[SearchAndScrapeErrorBody]] = _SearchAndScrapeError()
