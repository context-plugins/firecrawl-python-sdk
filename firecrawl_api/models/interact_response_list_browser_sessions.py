from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .session import Session, SessionDict


class InteractResponseListBrowserSessions(SdkBaseModel):
    success: Optional[bool] = UNSET
    sessions: Optional[list[Session]] = UNSET


class InteractResponseListBrowserSessionsDict(TypedDict):
    success: NotRequired[bool]
    sessions: NotRequired[list[SessionDict]]
