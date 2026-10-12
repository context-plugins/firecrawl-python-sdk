from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.crawl_errors402_error1 import CrawlErrors402Error1
from ..models.crawl_errors429_error1 import CrawlErrors429Error1
from ..models.crawl_errors500_error1 import CrawlErrors500Error1

GetCrawlErrorsErrorBody: TypeAlias = CrawlErrors402Error1 | CrawlErrors429Error1 | CrawlErrors500Error1 | RawError


@dataclass(frozen=True, slots=True)
class _GetCrawlErrorsError:
    def map(self, status_code: int, content: bytes) -> GetCrawlErrorsErrorBody:
        match status_code:
            case 402:
                return decode_json[CrawlErrors402Error1](content)
            case 429:
                return decode_json[CrawlErrors429Error1](content)
            case 500:
                return decode_json[CrawlErrors500Error1](content)
            case _:
                return RawError(status_code, content)


get_crawl_errors_error_mapper: Final[ErrorMapper[GetCrawlErrorsErrorBody]] = _GetCrawlErrorsError()
