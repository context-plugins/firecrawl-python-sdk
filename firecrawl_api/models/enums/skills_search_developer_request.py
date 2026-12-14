from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class SkillsSearchDeveloperRequest(str, Enum):
    """Set to ``only`` to limit the search to indexed agent-skill files."""

    ONLY = "only"

    __str__ = str.__str__


SkillsSearchDeveloperRequestOrStr: TypeAlias = Annotated[
    SkillsSearchDeveloperRequest | str, open_enum_validator(SkillsSearchDeveloperRequest)
]
