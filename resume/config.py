"""Settings that differ between machines. They come from environment variables only."""
import os
from collections.abc import Mapping
from dataclasses import dataclass
from pathlib import Path


class ConfigError(Exception):
    """An environment variable has a value that cannot be used."""


@dataclass(frozen=True)
class Settings:
    output_dir: Path = Path(".")
    browser: str | None = None
    host: str = "127.0.0.1"
    port: int = 8000
    log_level: str = "INFO"

    @classmethod
    def from_environment(cls, env: Mapping[str, str] = os.environ) -> "Settings":
        port = env.get("PORT", str(cls.port))
        if not port.isdecimal() or int(port) > 65535:
            raise ConfigError(f"PORT must be a number from 0 to 65535, not {port!r}")
        log_level = env.get("LOG_LEVEL", cls.log_level).upper()
        if log_level not in ("DEBUG", "INFO", "WARNING", "ERROR"):
            raise ConfigError(f"LOG_LEVEL must be DEBUG, INFO, WARNING or ERROR, not {log_level!r}")
        return cls(
            output_dir=Path(env.get("RESUME_OUTPUT_DIR") or cls.output_dir),
            browser=env.get("RESUME_BROWSER") or None,
            host=env.get("HOST") or cls.host,
            port=int(port),
            log_level=log_level,
        )
