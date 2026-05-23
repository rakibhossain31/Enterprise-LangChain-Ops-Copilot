from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[2]
DATA_DIR = PROJECT_ROOT / "data"
ARTIFACTS_DIR = PROJECT_ROOT / "artifacts"
DEFAULT_INDEX_DIR = ARTIFACTS_DIR / "index"
DEFAULT_DB_PATH = ARTIFACTS_DIR / "copilot.db"
