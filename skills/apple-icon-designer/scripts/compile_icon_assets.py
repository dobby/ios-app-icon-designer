#!/usr/bin/env python3
"""Compile an Icon Composer .icon package with actool."""

from __future__ import annotations

import argparse
import json
import os
import plistlib
import subprocess
from pathlib import Path


def run(command: list[str], env: dict[str, str] | None = None) -> subprocess.CompletedProcess[str]:
    return subprocess.run(command, check=True, env=env, text=True, capture_output=True)


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Compile an Icon Composer .icon package into Assets.car and icon plist metadata."
    )
    parser.add_argument("icon", type=Path, help="Path to .icon package")
    parser.add_argument("--output", type=Path, required=True, help="Compilation output directory")
    parser.add_argument(
        "--platform",
        default="macosx",
        help="actool platform, such as macosx, iphoneos, iphonesimulator, or watchos.",
    )
    parser.add_argument(
        "--minimum-deployment-target",
        default="14.0",
        help="Minimum deployment target passed to actool.",
    )
    parser.add_argument(
        "--app-icon",
        help="App icon name. Defaults to the .icon package filename without extension.",
    )
    parser.add_argument(
        "--developer-dir",
        type=Path,
        default=Path("/Applications/Xcode.app/Contents/Developer"),
        help="Xcode developer directory used as DEVELOPER_DIR.",
    )
    parser.add_argument(
        "--skip-assetutil",
        action="store_true",
        help="Skip assetutil inspection after compilation.",
    )
    args = parser.parse_args()

    if not args.icon.exists():
        raise SystemExit(f"Icon package not found: {args.icon}")
    if args.icon.suffix != ".icon":
        raise SystemExit(f"Expected a .icon package, got: {args.icon}")

    app_icon = args.app_icon or args.icon.stem
    args.output.mkdir(parents=True, exist_ok=True)
    partial_plist = args.output / "asset-info.plist"

    env = os.environ.copy()
    env["DEVELOPER_DIR"] = str(args.developer_dir)

    run(
        [
            "xcrun",
            "actool",
            str(args.icon),
            "--compile",
            str(args.output),
            "--platform",
            args.platform,
            "--minimum-deployment-target",
            args.minimum_deployment_target,
            "--app-icon",
            app_icon,
            "--output-partial-info-plist",
            str(partial_plist),
        ],
        env=env,
    )

    assets_car = args.output / "Assets.car"
    generated_icns = args.output / f"{app_icon}.icns"
    missing = [path for path in (assets_car, partial_plist) if not path.exists()]
    if missing:
        raise SystemExit("actool did not create expected output: " + ", ".join(map(str, missing)))

    print(assets_car)
    if generated_icns.exists():
        print(generated_icns)
    print(partial_plist)

    with partial_plist.open("rb") as handle:
        plist = plistlib.load(handle)
    for key in ("CFBundleIconFile", "CFBundleIconName"):
        if key in plist:
            print(f"{key}={plist[key]}")

    if not args.skip_assetutil:
        result = run(["xcrun", "assetutil", "--info", str(assets_car)], env=env)
        try:
            entries = json.loads(result.stdout)
        except json.JSONDecodeError:
            print(result.stdout)
        else:
            idioms = sorted({entry.get("Idiom") for entry in entries if entry.get("Idiom")})
            names = sorted({entry.get("Name") for entry in entries if entry.get("Name")})
            appearances = sorted(
                {
                    entry.get("Appearance")
                    for entry in entries
                    if isinstance(entry.get("Appearance"), str)
                }
            )
            render_modes = sorted(
                {
                    entry.get("RenderMode")
                    for entry in entries
                    if isinstance(entry.get("RenderMode"), str)
                }
            )
            print(f"assetutil entries={len(entries)}")
            if names:
                print("asset names=" + ", ".join(names))
            if idioms:
                print("idioms=" + ", ".join(idioms))
            if appearances:
                print("appearances=" + ", ".join(appearances))
            if render_modes:
                print("render modes=" + ", ".join(render_modes))

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
