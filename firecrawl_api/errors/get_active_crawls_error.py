from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.crawl_active402_error_get_active_crawls import CrawlActive402ErrorGetActiveCrawls
from ..models.crawl_active429_error_get_active_crawls import CrawlActive429ErrorGetActiveCrawls
from ..models.crawl_active500_error_get_active_crawls import CrawlActive500ErrorGetActiveCrawls

GetActiveCrawlsErrorBody: TypeAlias = (
    CrawlActive402ErrorGetActiveCrawls
    | CrawlActive429ErrorGetActiveCrawls
    | CrawlActive500ErrorGetActiveCrawls
    | RawError
)


@dataclass(frozen=True, slots=True)
class _GetActiveCrawlsError:
    def map(self, status_code: int, content: bytes) -> GetActiveCrawlsErrorBody:
        match status_code:
            case 402:
                return decode_json[CrawlActive402ErrorGetActiveCrawls](content)
            case 429:
                return decode_json[CrawlActive429ErrorGetActiveCrawls](content)
            case 500:
                return decode_json[CrawlActive500ErrorGetActiveCrawls](content)
            case _:
                return RawError(status_code, content)


get_active_crawls_error_mapper: Final[ErrorMapper[GetActiveCrawlsErrorBody]] = _GetActiveCrawlsError()
