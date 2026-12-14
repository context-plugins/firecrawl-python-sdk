from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.search408_error_search_and_scrape import Search408ErrorSearchAndScrape
from ..models.search500_error_search_and_scrape import Search500ErrorSearchAndScrape

SearchAndScrapeErrorBody: TypeAlias = Search408ErrorSearchAndScrape | Search500ErrorSearchAndScrape | RawError


@dataclass(frozen=True, slots=True)
class _SearchAndScrapeError:
    def map(self, status_code: int, content: bytes) -> SearchAndScrapeErrorBody:
        match status_code:
            case 408:
                return decode_json[Search408ErrorSearchAndScrape](content)
            case 500:
                return decode_json[Search500ErrorSearchAndScrape](content)
            case _:
                return RawError(status_code, content)


search_and_scrape_error_mapper: Final[ErrorMapper[SearchAndScrapeErrorBody]] = _SearchAndScrapeError()
