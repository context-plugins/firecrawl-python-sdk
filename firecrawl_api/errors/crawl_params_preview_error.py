from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.crawl_params_preview400_error_crawl_params_preview import CrawlParamsPreview400ErrorCrawlParamsPreview
from ..models.crawl_params_preview401_error_crawl_params_preview import CrawlParamsPreview401ErrorCrawlParamsPreview
from ..models.crawl_params_preview500_error_crawl_params_preview import CrawlParamsPreview500ErrorCrawlParamsPreview

CrawlParamsPreviewErrorBody: TypeAlias = (
    CrawlParamsPreview400ErrorCrawlParamsPreview
    | CrawlParamsPreview401ErrorCrawlParamsPreview
    | CrawlParamsPreview500ErrorCrawlParamsPreview
    | RawError
)


@dataclass(frozen=True, slots=True)
class _CrawlParamsPreviewError:
    def map(self, status_code: int, content: bytes) -> CrawlParamsPreviewErrorBody:
        match status_code:
            case 400:
                return decode_json[CrawlParamsPreview400ErrorCrawlParamsPreview](content)
            case 401:
                return decode_json[CrawlParamsPreview401ErrorCrawlParamsPreview](content)
            case 500:
                return decode_json[CrawlParamsPreview500ErrorCrawlParamsPreview](content)
            case _:
                return RawError(status_code, content)


crawl_params_preview_error_mapper: Final[ErrorMapper[CrawlParamsPreviewErrorBody]] = _CrawlParamsPreviewError()
