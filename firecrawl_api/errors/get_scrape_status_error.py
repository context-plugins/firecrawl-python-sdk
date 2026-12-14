from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.scrape402_error_get_scrape_status_model import Scrape402ErrorGetScrapeStatusModel
from ..models.scrape429_error_get_scrape_status_model import Scrape429ErrorGetScrapeStatusModel
from ..models.scrape500_error_get_scrape_status_model import Scrape500ErrorGetScrapeStatusModel

GetScrapeStatusErrorBody: TypeAlias = (
    Scrape402ErrorGetScrapeStatusModel
    | Scrape429ErrorGetScrapeStatusModel
    | Scrape500ErrorGetScrapeStatusModel
    | RawError
)


@dataclass(frozen=True, slots=True)
class _GetScrapeStatusError:
    def map(self, status_code: int, content: bytes) -> GetScrapeStatusErrorBody:
        match status_code:
            case 402:
                return decode_json[Scrape402ErrorGetScrapeStatusModel](content)
            case 429:
                return decode_json[Scrape429ErrorGetScrapeStatusModel](content)
            case 500:
                return decode_json[Scrape500ErrorGetScrapeStatusModel](content)
            case _:
                return RawError(status_code, content)


get_scrape_status_error_mapper: Final[ErrorMapper[GetScrapeStatusErrorBody]] = _GetScrapeStatusError()
