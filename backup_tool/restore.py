import zipfile
from pathlib import Path
from .config import BACKUP_ROOT, RESTORE_ROOT
from .utils import ensure_dir
from .history import load_history
from .history import get_latest_backup


def restore_latest(project: str) -> Path:
    project_backup_dir = BACKUP_ROOT / project

    if not project_backup_dir.exists():
        raise FileNotFoundError(f"No backups found for project: {project}")

    latest = get_latest_backup(project_backup_dir)
    version = latest["version"]

    return restore_backup(project, version)

def find_backup_file(project_backup_dir: Path, version: str) -> Path:
    history = load_history(project_backup_dir)

    for entry in history["backups"]:
        if entry["version"] == version:
            return project_backup_dir / entry["file"]

    raise ValueError(f"Version {version} not found")


def restore_backup(project: str, version: str) -> Path:
    project_backup_dir = BACKUP_ROOT / project

    if not project_backup_dir.exists():
        raise FileNotFoundError(f"No backups found for project: {project}")

    archive_path = find_backup_file(project_backup_dir, version)

    if not archive_path.exists():
        raise FileNotFoundError(f"Backup file not found: {archive_path}")

    restore_path = RESTORE_ROOT / project / version
    ensure_dir(restore_path)

    with zipfile.ZipFile(archive_path, 'r') as zip_ref:
        zip_ref.extractall(restore_path)

    return restore_path
