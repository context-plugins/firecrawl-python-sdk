from __future__ import annotations

from typing import Annotated, TypeAlias

from pydantic import Field

from ...core import Unknown
from ..wait_by_duration import WaitByDuration, WaitByDurationDict
from ..wait_for_element import WaitForElement, WaitForElementDict

Wait: TypeAlias = Annotated[WaitByDuration | WaitForElement | Unknown, Field(union_mode="left_to_right")]

WaitDict: TypeAlias = WaitByDurationDict | WaitForElementDict
