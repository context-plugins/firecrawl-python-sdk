from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.status_cancelled import StatusCancelledOrStr


class BatchScrapeResponse(SdkBaseModel):
    status: Optional[StatusCancelledOrStr] = UNSET


class BatchScrapeResponseDict(TypedDict):
    status: NotRequired[StatusCancelledOrStr]
