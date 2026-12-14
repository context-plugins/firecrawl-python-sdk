from __future__ import annotations

from typing import Annotated, TypeAlias

from pydantic import Field

from ...core import Unknown

Keywords: TypeAlias = Annotated[str | list[str] | Unknown, Field(union_mode="left_to_right")]
"""Keywords extracted from the page, can be a string or array of strings"""

KeywordsDict: TypeAlias = str | list[str]
