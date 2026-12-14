from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TypeGitHub(str, Enum):
    GITHUB = "github"

    __str__ = str.__str__


TypeGitHubOrStr: TypeAlias = Annotated[TypeGitHub | str, open_enum_validator(TypeGitHub)]
