"""Application configuration schema."""

import logging

from pydantic import BaseModel, Field, field_validator
from pydantic_settings import SettingsConfigDict


class ConfigSchema(BaseModel):
    """Base application config schema with defaults for dev mode."""

    MODE: str = Field(default="dev", description="App mode for logs, dev or prod")
    LOG_LVL: str = Field(default="DEBUG")
    PORT: int = Field(default=9864)
    APIK: str = Field(default="")
    CHECK_UPDATES: bool = Field(
        default=True,
        description="Check for updates on application startup",
    )
    CHECK_PRERELEASES: bool = Field(
        default=False,
        description="Offer updates from GitHub pre-releases",
    )
    THEME: str = Field(
        default="dark_default",
        description="Theme id from registry (e.g. dark_default, kanagawa_wave)",
    )

    model_config = SettingsConfigDict(extra="allow", case_sensitive=True)

    @field_validator("LOG_LVL", mode="before")
    @classmethod
    def _canonical_log_level(cls, value: object) -> str:
        """Normalize a level name without rejecting the whole config.

        A ValidationError here would make ``Config`` recreate the file,
        losing settings such as ``APIK``. Unknown values fall back to
        ``INFO`` and are persisted only on the next explicit save.
        """
        if isinstance(value, str):
            name = value.strip().upper()
            levels = logging.getLevelNamesMapping()
            if name in levels:
                return logging.getLevelName(levels[name])
        return "INFO"
