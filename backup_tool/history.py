import json
from pathlib import Path
from .config import HISTORY_FILENAME
from .utils import ensure_dir

def remove_backup_entry(project_backup_dir: Path, version: str) -> dict:
    history_data = load_history(project_backup_dir)
    backups = history_data.get("backups", [])

    removed_entry = None
    kept_backups = []

    for entry in backups:
        if entry["version"] == version and removed_entry is None:
            removed_entry = entry
        else:
            kept_backups.append(entry)

    if removed_entry is None:
        raise ValueError(f"Version {version} not found")

    history_data["backups"] = kept_backups
    save_history(project_backup_dir, history_data)

    return removed_entry

def get_history_path(project_backup_dir: Path) -> Path:
    return project_backup_dir / HISTORY_FILENAME


def load_history(project_backup_dir: Path) -> dict:
    ensure_dir(project_backup_dir)
    history_path = get_history_path(project_backup_dir)

    if not history_path.exists():
        return {
            "project": project_backup_dir.name,
            "backups": []
        }

    with history_path.open("r", encoding="utf-8") as f:
        return json.load(f)


def save_history(project_backup_dir: Path, history_data: dict) -> None:
    ensure_dir(project_backup_dir)
    history_path = get_history_path(project_backup_dir)

    with history_path.open("w", encoding="utf-8") as f:
        json.dump(history_data, f, indent=2)


def get_next_version(history_data: dict) -> str:
    version_number = len(history_data["backups"]) + 1
    return f"v{version_number}"


def add_backup_entry(project_backup_dir: Path, entry: dict) -> None:
    history_data = load_history(project_backup_dir)
    history_data["backups"].append(entry)
    save_history(project_backup_dir, history_data)

def list_backups(project_backup_dir: Path) -> list:
    history_data = load_history(project_backup_dir)
    return history_data.get("backups", [])

def get_latest_backup(project_backup_dir: Path) -> dict:
    history = load_history(project_backup_dir)
    backups = history.get("backups", [])

    if not backups:
        raise ValueError("No backups available")

    return backups[-1]  # last entry = latest
