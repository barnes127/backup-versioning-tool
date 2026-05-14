# Backup Versioning Tool

A simple Python CLI tool for creating timestamped zip backups, tracking backup versions, and restoring project folders safely.

## Features

- Create timestamped project backups
- Save backups as zip archives
- Track backup history in JSON
- List available backup versions
- Restore a specific backup version
- Restore the latest backup
- Delete old backup versions
- Safe restore behavior that avoids overwriting original files
- Excludes backup folders, restore folders, Git metadata, virtual environments, and Python cache folders from archives

## Project Structure

```text
backup-versioning-tool/
├── backup_tool/
│   ├── __init__.py
│   ├── backup.py
│   ├── cli.py
│   ├── config.py
│   ├── history.py
│   ├── restore.py
│   └── utils.py
├── backups/
├── restores/
├── tests/
├── main.py
├── .gitignore
└── README.md

##Usage

Create a backup:
python3 main.py backup <folder>

List backups for a project:
python3 main.py list <project>

Restore a specific version:
python3 main.py restore <project> <version>

Restore the latest version:
python3 main.py latest <project>

Delete a backup version:
python3 main.py delete <project> <version>


Backups are stored in:
backups/<project-name>/

The tool excludes common generated or unsafe-to-backup folders:
backups
restores
.git
__pycache__
.venv
venv
Version

v1.0.0
