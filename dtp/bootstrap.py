"""Bootstrap a data product testing framework from templates."""

import shutil
from pathlib import Path

from dtp.config import MAPPINGS, get_dtp_version, get_template_path


def _copy_if_missing(src: Path, dst: Path, is_dir: bool = False) -> bool:
    """Copy src to dst only if dst does not exist. Return True if copied."""
    if dst.exists():
        return False
    dst.parent.mkdir(parents=True, exist_ok=True)
    if is_dir:
        shutil.copytree(src, dst)
    else:
        shutil.copy2(src, dst)
    return True


def run() -> None:
    """Bootstrap the data-tests template into the current directory."""
    cwd = Path.cwd()

    for rel_src, rel_dst, _ in MAPPINGS:
        src = get_template_path(rel_src)
        dst = cwd / rel_dst
        is_dir = src.is_dir()

        if _copy_if_missing(src, dst, is_dir):
            print(f"Created {rel_dst}")
        else:
            print(f"Skipped (exists): {rel_dst}")

    # Write version file for upgrade tracking
    version_file = cwd / ".dtp-version"
    version_file.write_text(get_dtp_version() + "\n")
    print(f"Created .dtp-version")
