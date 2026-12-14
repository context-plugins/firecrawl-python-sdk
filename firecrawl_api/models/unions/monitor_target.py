from __future__ import annotations

from typing import Annotated, TypeAlias

from pydantic import Field

from ...core import Unknown
from ..crawl_target import CrawlTarget, CrawlTargetDict
from ..scrape_target import ScrapeTarget, ScrapeTargetDict
from ..search_target import SearchTarget, SearchTargetDict

MonitorTarget: TypeAlias = Annotated[
    ScrapeTarget | CrawlTarget | SearchTarget | Unknown, Field(union_mode="left_to_right")
]

MonitorTargetDict: TypeAlias = ScrapeTargetDict | CrawlTargetDict | SearchTargetDict
