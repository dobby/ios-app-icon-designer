#!/usr/bin/env python3
"""Export Icon Composer renditions and optionally build a contact sheet."""

from __future__ import annotations

import argparse
import shutil
import subprocess
from pathlib import Path


ICTOOL = Path(
    "/Applications/Xcode.app/Contents/Applications/Icon Composer.app/Contents/Executables/ictool"
)

DEFAULT_RENDITIONS = {
    "iOS": ["Default", "Dark", "ClearLight", "ClearDark", "TintedLight", "TintedDark"],
    "macOS": ["Default", "Dark", "ClearLight", "ClearDark", "TintedLight", "TintedDark"],
    "watchOS": ["Default"],
}


def run(command: list[str]) -> None:
    subprocess.run(command, check=True)


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Export preview PNGs from an Icon Composer .icon package."
    )
    parser.add_argument("icon", type=Path, help="Path to .icon package")
    parser.add_argument("--output", type=Path, default=Path("icon-renders"))
    parser.add_argument(
        "--platform",
        choices=sorted(DEFAULT_RENDITIONS),
        default="iOS",
        help="Icon Composer preview platform.",
    )
    parser.add_argument(
        "--rendition",
        action="append",
        dest="renditions",
        help="Rendition to export. Repeat to override platform defaults.",
    )
    parser.add_argument("--width", type=int, default=512)
    parser.add_argument("--height", type=int, default=512)
    parser.add_argument("--scale", type=int, default=1)
    parser.add_argument(
        "--no-contact-sheet",
        action="store_true",
        help="Skip ImageMagick contact sheet generation even when magick is installed.",
    )
    args = parser.parse_args()

    if not args.icon.exists():
        raise SystemExit(f"Icon package not found: {args.icon}")
    if not ICTOOL.exists():
        raise SystemExit(f"ictool not found: {ICTOOL}")

    renditions = args.renditions or DEFAULT_RENDITIONS[args.platform]
    args.output.mkdir(parents=True, exist_ok=True)

    outputs: list[Path] = []
    for rendition in renditions:
        out = args.output / f"{args.platform}-{rendition}.png"
        run(
            [
                str(ICTOOL),
                str(args.icon),
                "--export-image",
                "--output-file",
                str(out),
                "--platform",
                args.platform,
                "--rendition",
                rendition,
                "--width",
                str(args.width),
                "--height",
                str(args.height),
                "--scale",
                str(args.scale),
            ]
        )
        outputs.append(out)

    if not args.no_contact_sheet and shutil.which("magick") and len(outputs) > 1:
        contact = args.output / f"{args.platform}-contact-sheet.png"
        run(["magick", *map(str, outputs), "+append", str(contact)])
        print(contact)
    else:
        for out in outputs:
            print(out)

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
