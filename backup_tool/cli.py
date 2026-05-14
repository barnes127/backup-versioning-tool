import argparse
from pathlib import Path
from .config import BACKUP_ROOT
from .history import list_backups
from .restore import restore_backup
from .restore import restore_latest
from .backup import create_backup, delete_backup


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="backup-tool",
        description="Backup and version project folders."
    )

    subparsers = parser.add_subparsers(dest="command", required=True)

    backup_parser = subparsers.add_parser("backup", help="Create a backup of a folder")
    backup_parser.add_argument("folder", help="Path to the folder to back up")

    restore_parser = subparsers.add_parser("restore", help="Restore a backup")
    restore_parser.add_argument("project", help="Project name")
    restore_parser.add_argument("version", help="Version to restore (e.g. v1)")

    list_parser = subparsers.add_parser("list", help="List backups for a project")
    list_parser.add_argument("project", help="Project name")

    latest_parser = subparsers.add_parser("latest", help="Restore latest backup")
    latest_parser.add_argument("project", help="Project name")

    delete_parser = subparsers.add_parser("delete", help="Delete a backup version")
    delete_parser.add_argument("project", help="Project name")
    delete_parser.add_argument("version", help="Version to delete (e.g. v1)")

    return parser


def run_cli() -> None:
    parser = build_parser()
    args = parser.parse_args()

    if args.command == "backup":
        archive_path = create_backup(args.folder)
        print(f"Backup created: {archive_path}")

    elif args.command == "delete":
        deleted_path = delete_backup(args.project, args.version)
        print(f"Deleted backup: {deleted_path}")

    elif args.command == "restore":
        restore_path = restore_backup(args.project, args.version)
        print(f"Restored to: {restore_path}")

    elif args.command == "latest":
        restore_path = restore_latest(args.project)
        print(f"Latest version restored to: {restore_path}")

    elif args.command == "list":
        project_dir = BACKUP_ROOT / args.project

        if not project_dir.exists():
            print(f"No backups found for project: {args.project}")
            return

        backups = list_backups(project_dir)

        print(f"\nProject: {args.project}")
        print("\nVersions:")
        print("-" * 40)

        if not backups:
            print("No backups found.")
            return

        for entry in backups:
            print(f"{entry['version']} | {entry['timestamp']} | {entry['file']}")
