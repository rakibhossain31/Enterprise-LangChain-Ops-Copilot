import os
from dataclasses import dataclass
from pathlib import Path
from .paths import DEFAULT_DB_PATH, DEFAULT_INDEX_DIR

@dataclass
class Settings:
    app_name: str = "Enterprise LangChain Ops Copilot"
    database_path: Path = Path(os.getenv("DATABASE_PATH", str(DEFAULT_DB_PATH)))
    index_dir: Path = Path(os.getenv("INDEX_DIR", str(DEFAULT_INDEX_DIR)))
    top_k: int = int(os.getenv("TOP_K", "5"))
    use_openai: bool = bool(os.getenv("OPENAI_API_KEY"))


def get_settings() -> Settings:
    settings = Settings()
    settings.database_path.parent.mkdir(parents=True, exist_ok=True)
    settings.index_dir.mkdir(parents=True, exist_ok=True)
    return settings
