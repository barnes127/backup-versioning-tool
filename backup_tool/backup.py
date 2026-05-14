import zipfile
from pathlib import Path
from .config import BACKUP_ROOT
from .utils import get_timestamp, ensure_dir, validate_source_folder, get_project_name
from .history import load_history, get_next_version, add_backup_entry, remove_backup_entry


def delete_backup(project: str, version: str) -> Path:
    project_backup_dir = BACKUP_ROOT / project

    if not project_backup_dir.exists():
        raise FileNotFoundError(f"No backups found for project: {project}")

    removed_entry = remove_backup_entry(project_backup_dir, version)
    archive_path = project_backup_dir / removed_entry["file"]

    if archive_path.exists():
        archive_path.unlink()

    return archive_path

EXCLUDED_DIRS = {"backups", "restores", ".git", "__pycache__", ".venv", "venv"}


def zip_folder(source_path: Path, output_zip: Path) -> None:
    with zipfile.ZipFile(output_zip, "w", zipfile.ZIP_DEFLATED) as zip_file:
        for file_path in source_path.rglob("*"):
            if file_path.is_dir():
                continue

            if any(part in EXCLUDED_DIRS for part in file_path.parts):
                continue

            archive_name = Path(source_path.name) / file_path.relative_to(source_path)
            zip_file.write(file_path, archive_name)

def create_backup(source_folder: str) -> Path:
    source_path = validate_source_folder(source_folder)
    project_name = get_project_name(source_path)

    project_backup_dir = BACKUP_ROOT / project_name
    ensure_dir(project_backup_dir)

    history_data = load_history(project_backup_dir)
    version = get_next_version(history_data)
    timestamp = get_timestamp()

    archive_base_name = f"{project_name}_{version}_{timestamp}"
    archive_path_no_ext = project_backup_dir / archive_base_name

    final_archive = archive_path_no_ext.with_suffix(".zip")
    zip_folder(source_path, final_archive)

    entry = {
        "version": version,
        "timestamp": timestamp,
        "file": Path(final_archive).name,
        "source": str(source_path),
    }
    add_backup_entry(project_backup_dir, entry)

    return Path(final_archive)
