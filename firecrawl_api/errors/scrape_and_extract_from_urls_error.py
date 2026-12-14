from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.batch_scrape402_error_model import BatchScrape402ErrorModel
from ..models.batch_scrape429_error_model import BatchScrape429ErrorModel
from ..models.batch_scrape500_error_model import BatchScrape500ErrorModel

ScrapeAndExtractFromUrlsErrorBody: TypeAlias = (
    BatchScrape402ErrorModel | BatchScrape429ErrorModel | BatchScrape500ErrorModel | RawError
)


@dataclass(frozen=True, slots=True)
class _ScrapeAndExtractFromUrlsError:
    def map(self, status_code: int, content: bytes) -> ScrapeAndExtractFromUrlsErrorBody:
        match status_code:
            case 402:
                return decode_json[BatchScrape402ErrorModel](content)
            case 429:
                return decode_json[BatchScrape429ErrorModel](content)
            case 500:
                return decode_json[BatchScrape500ErrorModel](content)
            case _:
                return RawError(status_code, content)


scrape_and_extract_from_urls_error_mapper: Final[
    ErrorMapper[ScrapeAndExtractFromUrlsErrorBody]
] = _ScrapeAndExtractFromUrlsError()
