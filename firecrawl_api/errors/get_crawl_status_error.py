from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.crawl402_error1 import Crawl402Error1
from ..models.crawl429_error1 import Crawl429Error1
from ..models.crawl500_error1 import Crawl500Error1

GetCrawlStatusErrorBody: TypeAlias = Crawl402Error1 | Crawl429Error1 | Crawl500Error1 | RawError


@dataclass(frozen=True, slots=True)
class _GetCrawlStatusError:
    def map(self, status_code: int, content: bytes) -> GetCrawlStatusErrorBody:
        match status_code:
            case 402:
                return decode_json[Crawl402Error1](content)
            case 429:
                return decode_json[Crawl429Error1](content)
            case 500:
                return decode_json[Crawl500Error1](content)
            case _:
                return RawError(status_code, content)


get_crawl_status_error_mapper: Final[ErrorMapper[GetCrawlStatusErrorBody]] = _GetCrawlStatusError()
