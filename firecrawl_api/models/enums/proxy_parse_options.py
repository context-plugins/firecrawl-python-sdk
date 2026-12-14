from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ProxyParseOptions(str, Enum):
    """Proxy mode for parse uploads. ``/parse`` supports only ``basic`` and ``auto``."""

    BASIC = "basic"
    AUTO = "auto"

    __str__ = str.__str__


ProxyParseOptionsOrStr: TypeAlias = Annotated[ProxyParseOptions | str, open_enum_validator(ProxyParseOptions)]
