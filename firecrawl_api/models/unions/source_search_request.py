from __future__ import annotations

from typing import Annotated, TypeAlias

from pydantic import Field

from ...core import Unknown
from ..images import Images, ImagesDict
from ..news import News, NewsDict
from ..web import Web, WebDict

SourceSearchRequest: TypeAlias = Annotated[Web | Images | News | Unknown, Field(union_mode="left_to_right")]

SourceSearchRequestDict: TypeAlias = WebDict | ImagesDict | NewsDict
