from __future__ import annotations

from typing import Annotated, TypeAlias

from pydantic import Field

from ...core import Unknown
from ..click import Click, ClickDict
from ..execute_java_script import ExecuteJavaScript, ExecuteJavaScriptDict
from ..generate_pdf import GeneratePdf, GeneratePdfDict
from ..press_a_key import PressAKey, PressAKeyDict
from ..scrape import Scrape, ScrapeDict
from ..screenshot_scrape_options import ScreenshotScrapeOptions, ScreenshotScrapeOptionsDict
from ..scroll import Scroll, ScrollDict
from ..write_text import WriteText, WriteTextDict
from .wait import Wait, WaitDict

Action: TypeAlias = Annotated[
    (
        Wait
        | Click
        | WriteText
        | PressAKey
        | ExecuteJavaScript
        | ScreenshotScrapeOptions
        | Scroll
        | Scrape
        | GeneratePdf
        | Unknown
    ),
    Field(union_mode="left_to_right"),
]

ActionDict: TypeAlias = (
    WaitDict
    | ClickDict
    | WriteTextDict
    | PressAKeyDict
    | ExecuteJavaScriptDict
    | ScreenshotScrapeOptionsDict
    | ScrollDict
    | ScrapeDict
    | GeneratePdfDict
)
