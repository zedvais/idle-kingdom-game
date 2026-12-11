#!/usr/bin/env python3
"""Copy Idle Kingdom's optimized art into Roblox Studio's local content folder.

This is only for local Studio previews (rbxasset:// paths). It does not upload
assets or change any published Roblox experience.
"""

from __future__ import annotations

import argparse
import os
from pathlib import Path
import shutil
import sys

PROJECT = Path(__file__).resolve().parent.parent
SOURCE = PROJECT / "artwork" / "optimized"
DESTINATION = Path("IdleKingdom") / "optimized"
EXPECTED_FILES = 100


def studio_content_candidates() -> list[Path]:
    home = Path.home()
    candidates = [
        Path("/Applications/RobloxStudio.app/Contents/Resources/content"),
        home / "Applications/RobloxStudio.app/Contents/Resources/content",
    ]
    local_app_data = os.environ.get("LOCALAPPDATA")
    if local_app_data:
        versions = Path(local_app_data) / "Roblox" / "Versions"
        if versions.is_dir():
            candidates.extend(
                (path / "content" for path in versions.iterdir() if path.is_dir())
            )
    return candidates


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--studio-content",
        type=Path,
        help="Path to Roblox Studio's content folder, if auto-detection fails.",
    )
    args = parser.parse_args()

    files = [path for path in SOURCE.rglob("*") if path.is_file()]
    if len(files) != EXPECTED_FILES:
        print(
            f"Expected {EXPECTED_FILES} optimized images in {SOURCE}, found {len(files)}.",
            file=sys.stderr,
        )
        print("Run: python3 artwork/jobs/optimize_artwork.py", file=sys.stderr)
        return 1

    if args.studio_content:
        content = args.studio_content.expanduser().resolve()
        if not content.is_dir():
            print(f"Studio content folder does not exist: {content}", file=sys.stderr)
            return 1
    else:
        content = next((path for path in studio_content_candidates() if path.is_dir()), None)
        if content is None:
            print("Could not find Roblox Studio's content folder.", file=sys.stderr)
            print("Open Studio once, then rerun this command. Alternatively pass:", file=sys.stderr)
            print("  --studio-content /path/to/RobloxStudio/content", file=sys.stderr)
            return 1

    target = content / DESTINATION
    target.mkdir(parents=True, exist_ok=True)
    for source in files:
        relative = source.relative_to(SOURCE)
        destination = target / relative
        destination.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(source, destination)

    print(f"Installed {len(files)} optimized images to: {target}")
    print("Restart Roblox Studio if it was open, then press Play.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
