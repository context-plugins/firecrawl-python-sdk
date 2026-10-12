from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.crawl404_error1 import Crawl404Error1
from ..models.crawl500_error1 import Crawl500Error1

CancelCrawlErrorBody: TypeAlias = Crawl404Error1 | Crawl500Error1 | RawError


@dataclass(frozen=True, slots=True)
class _CancelCrawlError:
    def map(self, status_code: int, content: bytes) -> CancelCrawlErrorBody:
        match status_code:
            case 404:
                return decode_json[Crawl404Error1](content)
            case 500:
                return decode_json[Crawl500Error1](content)
            case _:
                return RawError(status_code, content)


cancel_crawl_error_mapper: Final[ErrorMapper[CancelCrawlErrorBody]] = _CancelCrawlError()
