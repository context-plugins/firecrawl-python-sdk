from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.support_proxy_error_response import SupportProxyErrorResponse

SearchSupportDocsErrorBody: TypeAlias = SupportProxyErrorResponse | RawError


@dataclass(frozen=True, slots=True)
class _SearchSupportDocsError:
    def map(self, status_code: int, content: bytes) -> SearchSupportDocsErrorBody:
        match status_code:
            case 400 | 401 | 503 | 504:
                return decode_json[SupportProxyErrorResponse](content)
            case _:
                return RawError(status_code, content)


search_support_docs_error_mapper: Final[ErrorMapper[SearchSupportDocsErrorBody]] = _SearchSupportDocsError()
