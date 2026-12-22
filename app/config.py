"""Validate non-sensitive deployment metadata supplied by the pipeline."""
from dataclasses import dataclass
import os
import re

_VERSION = re.compile(r"^[0-9]+\.[0-9]+\.[0-9]+(?:[-+][A-Za-z0-9.-]+)?$")
_COMMIT = re.compile(r"^[0-9a-fA-F]{7,40}$")
_ENVIRONMENTS = {"local", "test", "staging", "production"}


@dataclass(frozen=True)
class Settings:
    version: str = "0.1.0"
    commit: str = "local"
    environment: str = "local"

    def __post_init__(self) -> None:
        if not _VERSION.fullmatch(self.version):
            raise ValueError("APP_VERSION must be a semantic version such as 0.1.0")
        if self.commit != "local" and not _COMMIT.fullmatch(self.commit):
            raise ValueError("BUILD_SHA must be a Git commit hash or 'local'")
        if self.environment not in _ENVIRONMENTS:
            raise ValueError("APP_ENV must be local, test, staging or production")
        if self.environment in {"staging", "production"} and self.commit == "local":
            raise ValueError("A real BUILD_SHA is required outside local/test")

    @classmethod
    def from_env(cls) -> "Settings":
        return cls(
            version=os.getenv("APP_VERSION", "0.1.0"),
            commit=os.getenv("BUILD_SHA", "local"),
            environment=os.getenv("APP_ENV", "local"),
        )
