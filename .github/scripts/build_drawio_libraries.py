#!/usr/bin/env python3
"""Package StagePlot-Remake PNG assets into draw.io (diagrams.net) custom libraries."""

from __future__ import annotations

import argparse
import base64
import io
import json
import os
import re
import struct
import subprocess
import tempfile
import time
import zipfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

CATEGORY_NAMES: dict[str, str] = {
    "agt": "Acoustic Guitar",
    "artist": "Artists and Musicians",
    "bass": "Bass and Amps",
    "choir": "Choir and Risers",
    "device": "Devices and FX",
    "dj": "DJ Gear",
    "drum": "Drums and Kits",
    "egt": "Electric Guitar and Amps",
    "equipment": "Stage Equipment and Racks",
    "gt_stand": "Guitar Stands",
    "io": "IO, Cables and Connectors",
    "keyborad": "Keyboards and Organs",
    "mic": "Microphones",
    "mic_stand": "Mic Stands",
    "monitor": "Stage Monitors and IEM",
    "music_stand": "Music Stands",
    "pedal": "Effect Pedals",
    "percussion": "Percussion",
    "piano": "Pianos",
    "pluck": "Plucked Strings",
    "power": "Power and Distro",
    "saxphone": "Saxophones",
    "seat": "Seats and Stools",
    "singer": "Singers",
    "speaker": "PA Speakers",
    "string": "Bowed Strings",
    "synth": "Synthesizers",
    "table": "Tables and Platforms",
    "wind": "Wind Instruments",
}

DEFAULT_CANVAS_MAX = 120


def clean_title(stem: str) -> str:
    """Strip internal batch suffixes for clean display titles in draw.io."""
    return re.sub(r"_online$", "", stem)


def category_display_name(folder_name: str) -> str:
    if folder_name in CATEGORY_NAMES:
        return CATEGORY_NAMES[folder_name]
    return folder_name.replace("_", " ").strip().title()


def canvas_dimensions(width: int, height: int, max_dim: int = DEFAULT_CANVAS_MAX) -> tuple[int, int]:
    if width <= 0 or height <= 0:
        return (max_dim, max_dim)
    scale = min(max_dim / width, max_dim / height)
    return max(1, round(width * scale)), max(1, round(height * scale))


def read_png_size(path: Path) -> tuple[int, int]:
    with path.open("rb") as f:
        header = f.read(24)
    if len(header) < 24 or header[:8] != b"\x89PNG\r\n\x1a\n":
        raise ValueError(f"Not a valid PNG file: {path}")
    return struct.unpack(">II", header[16:24])


def encode_both_pillow(
    path: Path,
    webp_max_px: int,
    webp_quality: int,
    png_max_px: int,
    build_png: bool,
) -> tuple[str, dict, dict | None]:
    """Decode each PNG once and emit both WebP and PNG mxlibrary entries."""
    from PIL import Image

    resampling = getattr(Image, "Resampling", Image).LANCZOS
    title = clean_title(path.stem)

    with Image.open(path) as src:
        img = src.convert("RGBA")
        orig_w, orig_h = img.size
        w, h = canvas_dimensions(orig_w, orig_h, DEFAULT_CANVAS_MAX)

        # WebP variant (fast method=4; visually identical to method=6 and ~8x faster)
        im_w = img
        if max(orig_w, orig_h) > webp_max_px:
            im_w = img.copy()
            im_w.thumbnail((webp_max_px, webp_max_px), resampling)
        buf_w = io.BytesIO()
        im_w.save(buf_w, format="WEBP", quality=webp_quality, method=4)
        webp_entry = {
            "data": f"data:image/webp;base64,{base64.b64encode(buf_w.getvalue()).decode('ascii')}",
            "w": w,
            "h": h,
            "title": title,
            "aspect": "fixed",
        }

        png_entry = None
        if build_png:
            im_p = img
            if max(orig_w, orig_h) > png_max_px:
                im_p = img.copy()
                im_p.thumbnail((png_max_px, png_max_px), resampling)
            buf_p = io.BytesIO()
            im_p.save(buf_p, format="PNG", compress_level=6)
            png_entry = {
                "data": f"data:image/png;base64,{base64.b64encode(buf_p.getvalue()).decode('ascii')}",
                "w": w,
                "h": h,
                "title": title,
                "aspect": "fixed",
            }

    return path.name, webp_entry, png_entry


def _encode_ffmpeg_one(path: Path, fmt: str, max_px: int, quality: int) -> bytes:
    ext = f".{fmt}"
    with tempfile.NamedTemporaryFile(suffix=ext, delete=False) as tmp:
        tmp_path = Path(tmp.name)
    try:
        vf = f"scale='min({max_px},iw)':'min({max_px},ih)':force_original_aspect_ratio=decrease"
        if fmt == "webp":
            cmd = [
                "ffmpeg", "-y", "-loglevel", "error",
                "-i", str(path), "-vf", vf,
                "-c:v", "libwebp", "-q:v", str(quality),
                str(tmp_path),
            ]
        else:
            cmd = [
                "ffmpeg", "-y", "-loglevel", "error",
                "-i", str(path), "-vf", vf,
                "-compression_level", "6",
                str(tmp_path),
            ]
        subprocess.run(cmd, check=True)
        return tmp_path.read_bytes()
    finally:
        tmp_path.unlink(missing_ok=True)


def encode_both_ffmpeg(
    path: Path,
    webp_max_px: int,
    webp_quality: int,
    png_max_px: int,
    build_png: bool,
) -> tuple[str, dict, dict | None]:
    orig_w, orig_h = read_png_size(path)
    w, h = canvas_dimensions(orig_w, orig_h, DEFAULT_CANVAS_MAX)
    title = clean_title(path.stem)

    webp_bytes = _encode_ffmpeg_one(path, "webp", webp_max_px, webp_quality)
    webp_entry = {
        "data": f"data:image/webp;base64,{base64.b64encode(webp_bytes).decode('ascii')}",
        "w": w,
        "h": h,
        "title": title,
        "aspect": "fixed",
    }

    png_entry = None
    if build_png:
        png_bytes = _encode_ffmpeg_one(path, "png", png_max_px, 0)
        png_entry = {
            "data": f"data:image/png;base64,{base64.b64encode(png_bytes).decode('ascii')}",
            "w": w,
            "h": h,
            "title": title,
            "aspect": "fixed",
        }
    return path.name, webp_entry, png_entry


def write_mxlibrary(entries: list[dict], out_path: Path) -> None:
    out_path.parent.mkdir(parents=True, exist_ok=True)
    payload = json.dumps(entries, ensure_ascii=False, separators=(",", ":"))
    out_path.write_text(f"<mxlibrary>{payload}</mxlibrary>\n", encoding="utf-8")


def build_readme(version: str, fmt: str, max_px: int, cat_count: int, asset_count: int) -> str:
    return (
        f"StagePlot-Remake Draw.IO Library Pack ({version})\n"
        f"Format: {fmt.upper()} (max {max_px}px, transparent alpha)\n"
        f"Categories: {cat_count} | Assets: {asset_count}\n\n"
        "How to import into draw.io (diagrams.net):\n"
        "1. Open draw.io (web or desktop).\n"
        "2. Go to File -> Open Library -> Device.\n"
        "3. Select any category .xml file (or All-StagePlot-Remake.xml).\n\n"
        "License: MIT License (commercial use permitted).\n"
    )


def package_zip(lib_files: list[Path], zip_path: Path, readme_text: str) -> None:
    zip_path.parent.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(zip_path, "w", compression=zipfile.ZIP_DEFLATED, compresslevel=6) as zf:
        for xml_file in lib_files:
            zf.write(xml_file, arcname=xml_file.name)
        zf.writestr("README.txt", readme_text)


def parse_args() -> argparse.Namespace:
    p = argparse.ArgumentParser(description="Build draw.io custom libraries from remake PNGs.")
    p.add_argument("--input-dir", type=Path, default=Path("remake"), help="Source directory of category PNG folders.")
    p.add_argument("--output-dir", type=Path, default=Path("dist"), help="Output directory for release artifacts.")
    p.add_argument("--version", type=str, default="dev", help="Release tag or version label.")
    p.add_argument("--backend", choices=["auto", "pillow", "ffmpeg"], default="auto")
    p.add_argument("--webp-max-size", type=int, default=512)
    p.add_argument("--webp-quality", type=int, default=85)
    p.add_argument("--png-max-size", type=int, default=384)
    p.add_argument("--workers", type=int, default=0, help="Thread count (0 = auto).")
    p.add_argument("--skip-png", action="store_true", help="Only build the compact WebP draw.io library pack.")
    return p.parse_args()


def resolve_backend(requested: str) -> str:
    if requested != "auto":
        return requested
    try:
        import PIL  # noqa: F401
        return "pillow"
    except ImportError:
        return "ffmpeg"


def main() -> None:
    t0 = time.monotonic()
    args = parse_args()
    backend = resolve_backend(args.backend)
    input_dir = args.input_dir
    out_dir = args.output_dir
    version = args.version
    build_png = not args.skip_png
    workers = args.workers or max(2, min(8, os.cpu_count() or 4))

    if not input_dir.is_dir():
        raise SystemExit(f"Input directory not found: {input_dir}")

    encoder = encode_both_pillow if backend == "pillow" else encode_both_ffmpeg
    print(f"Using backend={backend}, workers={workers}, build_png={build_png}", flush=True)

    categories = sorted(p for p in input_dir.iterdir() if p.is_dir())
    webp_lib_dir = out_dir / "drawio-webp"
    png_lib_dir = out_dir / "drawio-png"
    webp_files: list[Path] = []
    png_files: list[Path] = []
    all_webp_entries: list[dict] = []
    all_png_entries: list[dict] = []
    cat_count = 0
    total_assets = 0

    with ThreadPoolExecutor(max_workers=workers) as pool:
        for cat_dir in categories:
            pngs = sorted(cat_dir.glob("*.png"), key=lambda p: p.name.lower())
            if not pngs:
                continue
            cat_count += 1
            display = category_display_name(cat_dir.name)
            results = list(
                pool.map(
                    lambda p: encoder(p, args.webp_max_size, args.webp_quality, args.png_max_size, build_png),
                    pngs,
                )
            )
            results.sort(key=lambda r: r[0].lower())
            webp_entries = [r[1] for r in results]
            all_webp_entries.extend(webp_entries)
            total_assets += len(webp_entries)

            w_xml = webp_lib_dir / f"{display}.xml"
            write_mxlibrary(webp_entries, w_xml)
            webp_files.append(w_xml)

            if build_png:
                png_entries = [r[2] for r in results if r[2] is not None]
                all_png_entries.extend(png_entries)
                p_xml = png_lib_dir / f"{display}.xml"
                write_mxlibrary(png_entries, p_xml)
                png_files.append(p_xml)

            print(f"  [{cat_count:02d}] {display}: {len(pngs)} assets ({time.monotonic() - t0:.1f}s)", flush=True)

    if all_webp_entries:
        combined_xml = webp_lib_dir / "All-StagePlot-Remake.xml"
        write_mxlibrary(all_webp_entries, combined_xml)
        webp_files.insert(0, combined_xml)

    webp_zip = out_dir / f"StagePlot-Remake-drawio-webp-{version}.zip"
    package_zip(
        webp_files,
        webp_zip,
        build_readme(version, "webp", args.webp_max_size, cat_count, total_assets),
    )
    print(
        f"Built WebP pack: {webp_zip} ({webp_zip.stat().st_size / 1024 / 1024:.2f} MB) "
        f"| {cat_count} categories, {total_assets} assets",
        flush=True,
    )

    if build_png:
        if all_png_entries:
            combined_png_xml = png_lib_dir / "All-StagePlot-Remake.xml"
            write_mxlibrary(all_png_entries, combined_png_xml)
            png_files.insert(0, combined_png_xml)
        png_zip = out_dir / f"StagePlot-Remake-drawio-png-{version}.zip"
        package_zip(
            png_files,
            png_zip,
            build_readme(version, "png", args.png_max_size, cat_count, total_assets),
        )
        print(
            f"Built PNG pack:  {png_zip} ({png_zip.stat().st_size / 1024 / 1024:.2f} MB) "
            f"| {cat_count} categories, {total_assets} assets",
            flush=True,
        )

    print(f"Done in {time.monotonic() - t0:.1f}s.", flush=True)


if __name__ == "__main__":
    main()
