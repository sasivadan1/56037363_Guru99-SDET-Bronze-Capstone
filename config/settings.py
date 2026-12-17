"""Read and validate runtime configuration from the project .env file."""
from dataclasses import dataclass
from pathlib import Path
from urllib.parse import urlsplit

from dotenv import dotenv_values

ROOT = Path(__file__).resolve().parents[1]


@dataclass(frozen=True)
class Settings:
    base_url: str
    browsers: tuple[str, ...]
    login_title: str
    manager_title: str
    manager_path: str
    wait_time: int
    page_load_timeout: int
    data_file: Path
    data_sheet: str
    headless: bool
    browser_hold: int

    @classmethod
    def load(cls, env_file: Path = ROOT / ".env") -> "Settings":
        if not env_file.is_file():
            raise ValueError("Missing .env configuration file.")
        values = dotenv_values(env_file, interpolate=False)

        def required(key: str) -> str:
            value = values.get(key)
            if not value or not value.strip():
                raise ValueError(f"Missing configuration value: {key}")
            return value.strip()

        def positive_int(key: str) -> int:
            try:
                number = int(required(key))
            except ValueError as exc:
                raise ValueError(f"{key} must be a positive integer.") from exc
            if number <= 0:
                raise ValueError(f"{key} must be a positive integer.")
            return number

        browsers = tuple(part.strip().lower() for part in required("BROWSER").split(","))
        if not set(browsers) <= {"chrome", "edge"} or len(set(browsers)) != len(browsers):
            raise ValueError("BROWSER must be chrome, edge, or chrome,edge (no duplicates).")
        base_url = required("BASE_URL")
        parsed = urlsplit(base_url)
        if parsed.scheme not in {"http", "https"} or not parsed.hostname:
            raise ValueError("BASE_URL must be an absolute HTTP(S) URL.")
        manager_path = required("MANAGER_PATH")
        if not manager_path.startswith("/"):
            raise ValueError("MANAGER_PATH must start with '/'.")
        headless = required("HEADLESS").lower()
        if headless not in {"true", "false"}:
            raise ValueError("HEADLESS must be true or false.")
        return cls(
            base_url=base_url,
            browsers=browsers,
            login_title=required("LOGIN_TITLE"),
            manager_title=required("MANAGER_TITLE"),
            manager_path=manager_path,
            wait_time=positive_int("WAIT_TIME"),
            page_load_timeout=positive_int("PAGE_LOAD_TIMEOUT"),
            data_file=(env_file.resolve().parent / required("TEST_DATA_FILE")).resolve(),
            data_sheet=required("TEST_DATA_SHEET"),
            headless=headless == "true",
            browser_hold=positive_int("BROWSER_HOLD"),
        )
