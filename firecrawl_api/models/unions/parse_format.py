from __future__ import annotations

from typing import Annotated, TypeAlias

from pydantic import Field

from ...core import Unknown
from ..html import Html, HtmlDict
from ..images import Images, ImagesDict
from ..json import Json, JsonDict
from ..links import Links, LinksDict
from ..markdown import Markdown, MarkdownDict
from ..raw_html import RawHtml, RawHtmlDict
from ..summary import Summary, SummaryDict

ParseFormat: TypeAlias = Annotated[
    Markdown | Summary | Html | RawHtml | Links | Images | Json | Unknown, Field(union_mode="left_to_right")
]

ParseFormatDict: TypeAlias = MarkdownDict | SummaryDict | HtmlDict | RawHtmlDict | LinksDict | ImagesDict | JsonDict
