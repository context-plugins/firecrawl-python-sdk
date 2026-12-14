from __future__ import annotations

from typing import Any

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.event_webhook import EventWebhookOrStr


class WebhookCrawlRequest(SdkBaseModel):
    """A webhook specification object."""

    url: str
    """The URL to send the webhook to. This will trigger for crawl started (crawl.started), every page crawled
    (crawl.page) and when the crawl is completed (crawl.completed or crawl.failed). The response will be the same as the
    ``/scrape`` endpoint."""

    headers: Optional[dict[str, str]] = UNSET
    """Headers to send to the webhook URL."""

    metadata: Optional[dict[str, Any]] = UNSET
    """Custom metadata that will be included in all webhook payloads for this crawl"""

    events: Optional[list[EventWebhookOrStr]] = UNSET
    """Type of events that should be sent to the webhook URL. (default: all)"""


class WebhookCrawlRequestDict(TypedDict):
    url: str
    headers: NotRequired[dict[str, str]]
    metadata: NotRequired[dict[str, Any]]
    events: NotRequired[list[EventWebhookOrStr]]
