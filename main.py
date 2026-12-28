#!/usr/bin/env python3
"""Copy the robot-bread image to the make.fun output directory."""
import os
import shutil
import stat
from pathlib import Path


def main() -> None:
    here = Path(__file__).resolve().parent
    source = here / "robot.png"
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    destination = output_dir / "entry.png"
    shutil.copyfile(source, destination)
    if destination.stat().st_size > 1024 * 1024:
        raise SystemExit("entry.png exceeds 1 MiB limit")
    destination.chmod(destination.stat().st_mode | stat.S_IRUSR | stat.S_IRGRP | stat.S_IROTH)
    print(f"Wrote {destination} ({destination.stat().st_size} bytes)")


if __name__ == "__main__":
    main()
