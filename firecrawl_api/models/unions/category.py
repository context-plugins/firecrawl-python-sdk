from __future__ import annotations

from typing import Annotated, TypeAlias

from pydantic import Field

from ...core import Unknown
from ..git_hub import GitHub, GitHubDict
from ..pdf import Pdf, PdfDict
from ..research import Research, ResearchDict

Category: TypeAlias = Annotated[GitHub | Research | Pdf | Unknown, Field(union_mode="left_to_right")]

CategoryDict: TypeAlias = GitHubDict | ResearchDict | PdfDict
