"""Upgrade template files - add new files, optionally overwrite existing."""

import shutil
from pathlib import Path

from dtp.config import MAPPINGS, get_dtp_version, get_template_path


def _sync_file(src: Path, dst: Path, overwrite: bool) -> str | None:
    """Copy file. Returns 'created' | 'updated' | 'skipped' | None if src missing."""
    if not src.is_file():
        return None
    if not dst.exists():
        dst.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(src, dst)
        return "created"
    if overwrite:
        shutil.copy2(src, dst)
        return "updated"
    return "skipped"


def _sync_dir(src: Path, dst: Path, overwrite: bool, rel_dst: str) -> list[tuple[str, str]]:
    """Sync directory contents. Returns [(rel_path, action), ...]."""
    results = []
    for item in src.rglob("*"):
        if item.is_file():
            rel = item.relative_to(src)
            target = dst / rel
            action = _sync_file(item, target, overwrite)
            if action:
                rel_str = str(Path(rel_dst) / rel)
                results.append((rel_str, action))
    return results


def run(force: bool = False) -> None:
    """Upgrade template files. Add new files; overwrite based on category and --force."""
    cwd = Path.cwd()
    version_file = cwd / ".dtp-version"

    if not version_file.exists():
        print("No .dtp-version found. Run 'dtp bootstrap data-tests' first.")
        return

    created = []
    updated = []
    skipped = []

    for rel_src, rel_dst, category in MAPPINGS:
        src = get_template_path(rel_src)
        dst = cwd / rel_dst

        if not src.exists():
            continue

        overwrite = (category == "overwritable") or force

        if src.is_dir():
            for path, action in _sync_dir(src, dst, overwrite, rel_dst):
                if action == "created":
                    created.append(path)
                elif action == "updated":
                    updated.append(path)
                else:
                    skipped.append(path)
        else:
            action = _sync_file(src, dst, overwrite)
            if action == "created":
                created.append(rel_dst)
            elif action == "updated":
                updated.append(rel_dst)
            elif action == "skipped":
                skipped.append(rel_dst)

    # Update version file
    version_file.write_text(get_dtp_version() + "\n")

    for p in created:
        print(f"Created {p}")
    for p in updated:
        print(f"Updated {p}")
    for p in skipped:
        print(f"Skipped (customized): {p}")

    if skipped and not force:
        print("\nTip: Use 'dtp upgrade --force' to overwrite customized files.")
