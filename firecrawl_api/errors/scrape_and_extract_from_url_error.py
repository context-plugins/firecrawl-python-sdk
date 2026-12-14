from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.scrape402_error_scrape_and_extract_from_url import Scrape402ErrorScrapeAndExtractFromUrl
from ..models.scrape429_error_scrape_and_extract_from_url import Scrape429ErrorScrapeAndExtractFromUrl
from ..models.scrape500_error_scrape_and_extract_from_url import Scrape500ErrorScrapeAndExtractFromUrl

ScrapeAndExtractFromUrlErrorBody: TypeAlias = (
    Scrape402ErrorScrapeAndExtractFromUrl
    | Scrape429ErrorScrapeAndExtractFromUrl
    | Scrape500ErrorScrapeAndExtractFromUrl
    | RawError
)


@dataclass(frozen=True, slots=True)
class _ScrapeAndExtractFromUrlError:
    def map(self, status_code: int, content: bytes) -> ScrapeAndExtractFromUrlErrorBody:
        match status_code:
            case 402:
                return decode_json[Scrape402ErrorScrapeAndExtractFromUrl](content)
            case 429:
                return decode_json[Scrape429ErrorScrapeAndExtractFromUrl](content)
            case 500:
                return decode_json[Scrape500ErrorScrapeAndExtractFromUrl](content)
            case _:
                return RawError(status_code, content)


scrape_and_extract_from_url_error_mapper: Final[
    ErrorMapper[ScrapeAndExtractFromUrlErrorBody]
] = _ScrapeAndExtractFromUrlError()
