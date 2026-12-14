from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import SdkBaseModel


class ProfileInteractRequest(SdkBaseModel):
    """Enable persistent storage across interact sessions. Data saved in one session can be loaded in a later session
    using the same name."""

    name: str
    """A name for the profile. Sessions with the same name share storage."""

    save_changes: bool = Field(default=True, alias="saveChanges")
    """When true, browser state is saved back to the profile on close. Set to false to load existing data without
    writing. Multiple non-saving sessions are allowed but only one saving session at a time."""


class ProfileInteractRequestDict(TypedDict):
    name: str
    save_changes: NotRequired[bool]
