from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.type_git_hub import TypeGitHubOrStr


class GitHub(SdkBaseModel):
    type_: TypeGitHubOrStr = Field(alias="type")


class GitHubDict(TypedDict):
    type_: TypeGitHubOrStr
