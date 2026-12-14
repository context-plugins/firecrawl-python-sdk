from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class Agent402ErrorStartAgent(SdkBaseModel):
    error: Optional[str] = UNSET


class Agent402ErrorStartAgentDict(TypedDict):
    error: NotRequired[str]
