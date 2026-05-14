from pathlib import Path
from datetime import datetime
from .config import TIMESTAMP_FORMAT


def get_timestamp() -> str:
    return datetime.now().strftime(TIMESTAMP_FORMAT)


def ensure_dir(path: Path) -> None:
    path.mkdir(parents=True, exist_ok=True)


def validate_source_folder(folder_path: str) -> Path:
    path = Path(folder_path).expanduser().resolve()
    if not path.exists():
        raise FileNotFoundError(f"Source folder does not exist: {path}")
    if not path.is_dir():
        raise NotADirectoryError(f"Source path is not a folder: {path}")
    return path


def get_project_name(source_path: Path) -> str:
    return source_path.name
