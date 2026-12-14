from __future__ import annotations

from typing import Annotated, TypeAlias

from pydantic import Field

from ...core import Unknown

Title: TypeAlias = Annotated[str | list[str] | Unknown, Field(union_mode="left_to_right")]
"""Title extracted from the page, can be a string or array of strings"""

TitleDict: TypeAlias = str | list[str]
