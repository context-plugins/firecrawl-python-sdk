from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class InteractExecute402ErrorExecuteBrowserCode(SdkBaseModel):
    error: Optional[str] = UNSET


class InteractExecute402ErrorExecuteBrowserCodeDict(TypedDict):
    error: NotRequired[str]
