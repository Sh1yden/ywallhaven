"""Pydantic schemas for Wallhaven API v1 responses.

Unknown fields are kept (``extra="allow"``) and serialization uses
``exclude_unset=True``, so validated payloads round-trip to the same
dicts the UI code already consumes. Every field is optional/defaulted
to keep the client tolerant of API payload variations.
"""

from pydantic import BaseModel, ConfigDict, Field


class TagInfo(BaseModel):
    """A single wallpaper tag as returned in wallpaper details."""

    model_config = ConfigDict(extra="allow")

    id: int = 0
    name: str = ""
    alias: str = ""
    category: str = ""
    purity: str = ""


class WallpaperInfo(BaseModel):
    """A wallpaper record from search results or detail responses."""

    model_config = ConfigDict(extra="allow")

    id: str = ""
    url: str = ""
    short_url: str = ""
    path: str = ""
    file_type: str = ""
    resolution: str = ""
    dimension: str = ""
    category: str = ""
    purity: str = ""
    views: int = 0
    favorites: int = 0
    uploader: str = ""
    colors: list[str] = Field(default_factory=list)
    tags: list[TagInfo] | None = None
    thumbs: dict[str, str] = Field(default_factory=dict)


class SearchResponse(BaseModel):
    """Response body of the /search endpoint."""

    model_config = ConfigDict(extra="allow")

    data: list[WallpaperInfo] = Field(default_factory=list)
    meta: dict = Field(default_factory=dict)


class WallpaperResponse(BaseModel):
    """Response body of the /w/{id} endpoint."""

    model_config = ConfigDict(extra="allow")

    data: WallpaperInfo | None = None
