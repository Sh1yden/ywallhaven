__all__ = [
    "ConfigSchema",
    "AssetInfo",
    "ReleaseInfo",
    "TagInfo",
    "WallpaperInfo",
    "SearchResponse",
    "WallpaperResponse",
]

from .config_schema import ConfigSchema
from .updater_schema import AssetInfo, ReleaseInfo
from .wallhaven_schema import (
    SearchResponse,
    TagInfo,
    WallpaperInfo,
    WallpaperResponse,
)
