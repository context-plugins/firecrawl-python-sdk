from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.crawl_errors402_error_get_crawl_errors import CrawlErrors402ErrorGetCrawlErrors
from ..models.crawl_errors429_error_get_crawl_errors import CrawlErrors429ErrorGetCrawlErrors
from ..models.crawl_errors500_error_get_crawl_errors import CrawlErrors500ErrorGetCrawlErrors

GetCrawlErrorsErrorBody: TypeAlias = (
    CrawlErrors402ErrorGetCrawlErrors | CrawlErrors429ErrorGetCrawlErrors | CrawlErrors500ErrorGetCrawlErrors | RawError
)


@dataclass(frozen=True, slots=True)
class _GetCrawlErrorsError:
    def map(self, status_code: int, content: bytes) -> GetCrawlErrorsErrorBody:
        match status_code:
            case 402:
                return decode_json[CrawlErrors402ErrorGetCrawlErrors](content)
            case 429:
                return decode_json[CrawlErrors429ErrorGetCrawlErrors](content)
            case 500:
                return decode_json[CrawlErrors500ErrorGetCrawlErrors](content)
            case _:
                return RawError(status_code, content)


get_crawl_errors_error_mapper: Final[ErrorMapper[GetCrawlErrorsErrorBody]] = _GetCrawlErrorsError()
