from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.batch_scrape404_error1 import BatchScrape404Error1
from ..models.batch_scrape500_error1 import BatchScrape500Error1

CancelBatchScrapeErrorBody: TypeAlias = BatchScrape404Error1 | BatchScrape500Error1 | RawError


@dataclass(frozen=True, slots=True)
class _CancelBatchScrapeError:
    def map(self, status_code: int, content: bytes) -> CancelBatchScrapeErrorBody:
        match status_code:
            case 404:
                return decode_json[BatchScrape404Error1](content)
            case 500:
                return decode_json[BatchScrape500Error1](content)
            case _:
                return RawError(status_code, content)


cancel_batch_scrape_error_mapper: Final[ErrorMapper[CancelBatchScrapeErrorBody]] = _CancelBatchScrapeError()
