from __future__ import annotations

from typing import Annotated, TypeAlias

from pydantic import Field

from ...core import Unknown
from ..research_paper_metadata_response import ResearchPaperMetadataResponse, ResearchPaperMetadataResponseDict
from ..research_read_paper_response import ResearchReadPaperResponse, ResearchReadPaperResponseDict

SearchResearchPapersResponse: TypeAlias = Annotated[
    ResearchReadPaperResponse | ResearchPaperMetadataResponse | Unknown, Field(union_mode="left_to_right")
]

SearchResearchPapersResponseDict: TypeAlias = ResearchReadPaperResponseDict | ResearchPaperMetadataResponseDict
