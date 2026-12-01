#!/usr/bin/env python3
"""Render an SVG file to a crisp Retina PNG using Headless Chrome + ffmpeg exact crop.

Handles:
1. Auto-escaping bare '&' outside XML entities + strict XML validation.
2. Sandbox-safe Chrome Headless flags (--no-sandbox + isolated temp --user-data-dir).
3. Chrome Headless bottom-wrap / window-chrome clipping workaround (height + 160, then exact ffmpeg crop).
"""
from __future__ import annotations

import argparse
import os
import re
import shutil
import subprocess
import tempfile
import xml.etree.ElementTree as ET
from pathlib import Path

DEFAULT_CHROME_PATHS = (
    os.environ.get("CHROME_BIN", ""),
    "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
    "/Applications/Chromium.app/Contents/MacOS/Chromium",
    shutil.which("google-chrome") or "",
    shutil.which("chromium") or "",
    shutil.which("chromium-browser") or "",
)


def find_chrome() -> str:
    for cand in DEFAULT_CHROME_PATHS:
        if cand and Path(cand).is_file():
            return cand
    raise FileNotFoundError("Chrome/Chromium binary not found. Set CHROME_BIN env var.")


def sanitize_and_validate_svg(svg_text: str) -> str:
    cleaned = re.sub(r"&(?!amp;|lt;|gt;|quot;|apos;|#\d+;|#x[0-9a-fA-F]+;)", "&amp;", svg_text)
    ET.fromstring(cleaned)
    return cleaned


def render_svg_to_png(
    svg_path: Path,
    png_path: Path,
    width: int,
    height: int,
    scale: int = 2,
    chrome_bin: str | None = None,
) -> None:
    chrome = chrome_bin or find_chrome()
    svg_text = sanitize_and_validate_svg(svg_path.read_text(encoding="utf-8"))
    svg_path.write_text(svg_text, encoding="utf-8")

    prof_dir = Path(tempfile.mkdtemp(prefix="svg_chrome_render_"))
    html_path = prof_dir / "render.html"
    raw_png = prof_dir / "raw.png"
    try:
        html_path.write_text(
            f"""<!doctype html>
<html><head><meta charset="utf-8"><style>
html,body{{margin:0;padding:0;width:{width}px;height:{height}px;overflow:hidden;background:#fff;}}
svg{{display:block;width:{width}px;height:{height}px;}}
</style></head><body>{svg_text}</body></html>""",
            encoding="utf-8",
        )
        cmd = [
            chrome,
            "--headless=new",
            "--disable-gpu",
            "--no-sandbox",
            f"--user-data-dir={prof_dir}",
            "--hide-scrollbars",
            f"--window-size={width},{height + 160}",
            f"--force-device-scale-factor={scale}",
            f"--screenshot={raw_png}",
            html_path.as_uri(),
        ]
        res = subprocess.run(cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
        if res.returncode != 0 or not raw_png.exists():
            raise RuntimeError(f"Chrome render failed ({res.returncode}): {res.stderr[:800]}")

        png_path.parent.mkdir(parents=True, exist_ok=True)
        subprocess.run(
            [
                "ffmpeg", "-y", "-v", "error", "-i", str(raw_png),
                "-vf", f"crop={width * scale}:{height * scale}:0:0",
                str(png_path),
            ],
            check=True,
        )
    finally:
        shutil.rmtree(prof_dir, ignore_errors=True)


def main() -> None:
    ap = argparse.ArgumentParser(description="Render SVG to Retina PNG via Headless Chrome + ffmpeg crop.")
    ap.add_argument("svg", type=Path, help="Input SVG path")
    ap.add_argument("png", type=Path, help="Output PNG path")
    ap.add_argument("--width", type=int, default=1920, help="Logical SVG width in px (default: 1920)")
    ap.add_argument("--height", type=int, default=1040, help="Logical SVG height in px (default: 1040)")
    ap.add_argument("--scale", type=int, default=2, help="Device scale factor (default: 2 -> 4K Retina)")
    args = ap.parse_args()
    render_svg_to_png(args.svg, args.png, args.width, args.height, args.scale)
    print(f"Rendered {args.png} ({args.width * args.scale}x{args.height * args.scale}, {args.png.stat().st_size // 1024} KB)")


if __name__ == "__main__":
    main()
