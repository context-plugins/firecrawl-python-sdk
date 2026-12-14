from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class RedactPiiEntity(str, Enum):
    """Public PII entity buckets supported by Firecrawl redaction."""

    PERSON = "PERSON"
    EMAIL = "EMAIL"
    PHONE = "PHONE"
    LOCATION = "LOCATION"
    FINANCIAL = "FINANCIAL"
    SECRET = "SECRET"

    __str__ = str.__str__


RedactPiiEntityOrStr: TypeAlias = Annotated[RedactPiiEntity | str, open_enum_validator(RedactPiiEntity)]
