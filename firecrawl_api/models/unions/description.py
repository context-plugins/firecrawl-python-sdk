from __future__ import annotations

from typing import Annotated, TypeAlias

from pydantic import Field

from ...core import Unknown

Description: TypeAlias = Annotated[str | list[str] | Unknown, Field(union_mode="left_to_right")]
"""Description extracted from the page, can be a string or array of strings"""

DescriptionDict: TypeAlias = str | list[str]
