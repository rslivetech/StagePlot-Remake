#!/usr/bin/env python3
"""Package StagePlot-Remake PNG assets into draw.io (diagrams.net) custom libraries."""

from __future__ import annotations

import argparse
import base64
import io
import json
import re
import struct
import subprocess
import tempfile
import zipfile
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


def encode_image_pillow(path: Path, fmt: str, max_px: int, quality: int) -> tuple[bytes, int, int]:
    from PIL import Image

    with Image.open(path) as img:
        img = img.convert("RGBA")
        orig_w, orig_h = img.size
        if max(orig_w, orig_h) > max_px:
            resampling = getattr(Image, "Resampling", Image).LANCZOS
            img.thumbnail((max_px, max_px), resampling)
        buf = io.BytesIO()
        if fmt == "webp":
            img.save(buf, format="WEBP", quality=quality, method=6)
        elif fmt == "png":
            img.save(buf, format="PNG", optimize=True)
        else:
            raise ValueError(f"Unsupported format: {fmt}")
        return buf.getvalue(), orig_w, orig_h


def encode_image_ffmpeg(path: Path, fmt: str, max_px: int, quality: int) -> tuple[bytes, int, int]:
    orig_w, orig_h = read_png_size(path)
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
        elif fmt == "png":
            cmd = [
                "ffmpeg", "-y", "-loglevel", "error",
                "-i", str(path), "-vf", vf,
                "-compression_level", "9",
                str(tmp_path),
            ]
        else:
            raise ValueError(f"Unsupported format: {fmt}")
        subprocess.run(cmd, check=True)
        return tmp_path.read_bytes(), orig_w, orig_h
    finally:
        tmp_path.unlink(missing_ok=True)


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
        "3. Select any category .xml file (or StagePlot-Remake-All.xml).\n\n"
        "License: MIT License (commercial use permitted).\n"
    )


def build_pack(
    input_dir: Path,
    lib_dir: Path,
    zip_path: Path,
    version: str,
    fmt: str,
    max_px: int,
    quality: int,
    backend: str,
    include_combined: bool,
) -> tuple[int, int]:
    encoder = encode_image_pillow if backend == "pillow" else encode_image_ffmpeg
    mime = "image/webp" if fmt == "webp" else "image/png"

    categories = sorted(p for p in input_dir.iterdir() if p.is_dir())
    all_entries: list[dict] = []
    lib_files: list[Path] = []
    cat_count = 0

    for cat_dir in categories:
        pngs = sorted(cat_dir.glob("*.png"), key=lambda p: p.name.lower())
        if not pngs:
            continue
        cat_count += 1
        display = category_display_name(cat_dir.name)
        entries: list[dict] = []

        for png in pngs:
            raw_bytes, orig_w, orig_h = encoder(png, fmt, max_px, quality)
            w, h = canvas_dimensions(orig_w, orig_h, DEFAULT_CANVAS_MAX)
            b64 = base64.b64encode(raw_bytes).decode("ascii")
            entry = {
                "data": f"data:{mime};base64,{b64}",
                "w": w,
                "h": h,
                "title": clean_title(png.stem),
                "aspect": "fixed",
            }
            entries.append(entry)
            all_entries.append(entry)

        out_xml = lib_dir / f"{display}.xml"
        write_mxlibrary(entries, out_xml)
        lib_files.append(out_xml)

    if include_combined and all_entries:
        combined_xml = lib_dir / "StagePlot-Remake-All.xml"
        write_mxlibrary(all_entries, combined_xml)
        lib_files.append(combined_xml)

    readme_text = build_readme(version, fmt, max_px, cat_count, len(all_entries))
    zip_path.parent.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(zip_path, "w", compression=zipfile.ZIP_DEFLATED, compresslevel=9) as zf:
        for xml_file in lib_files:
            zf.write(xml_file, arcname=xml_file.name)
        zf.writestr("README.txt", readme_text)

    return cat_count, len(all_entries)


def parse_args() -> argparse.Namespace:
    p = argparse.ArgumentParser(description="Build draw.io custom libraries from remake PNGs.")
    p.add_argument("--input-dir", type=Path, default=Path("remake"), help="Source directory of category PNG folders.")
    p.add_argument("--output-dir", type=Path, default=Path("dist"), help="Output directory for release artifacts.")
    p.add_argument("--version", type=str, default="dev", help="Release tag or version label.")
    p.add_argument("--backend", choices=["auto", "pillow", "ffmpeg"], default="auto")
    p.add_argument("--webp-max-size", type=int, default=512)
    p.add_argument("--webp-quality", type=int, default=85)
    p.add_argument("--png-max-size", type=int, default=384)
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
    args = parse_args()
    backend = resolve_backend(args.backend)
    input_dir = args.input_dir
    out_dir = args.output_dir
    version = args.version

    if not input_dir.is_dir():
        raise SystemExit(f"Input directory not found: {input_dir}")

    print(f"Using image backend: {backend}")

    webp_zip = out_dir / f"StagePlot-Remake-drawio-webp-{version}.zip"
    cats, assets = build_pack(
        input_dir=input_dir,
        lib_dir=out_dir / "drawio-webp",
        zip_path=webp_zip,
        version=version,
        fmt="webp",
        max_px=args.webp_max_size,
        quality=args.webp_quality,
        backend=backend,
        include_combined=True,
    )
    print(f"Built WebP pack: {webp_zip} ({webp_zip.stat().st_size / 1024 / 1024:.2f} MB) | {cats} categories, {assets} assets")

    if not args.skip_png:
        png_zip = out_dir / f"StagePlot-Remake-drawio-png-{version}.zip"
        cats_p, assets_p = build_pack(
            input_dir=input_dir,
            lib_dir=out_dir / "drawio-png",
            zip_path=png_zip,
            version=version,
            fmt="png",
            max_px=args.png_max_size,
            quality=0,
            backend=backend,
            include_combined=False,
        )
        print(f"Built PNG pack:  {png_zip} ({png_zip.stat().st_size / 1024 / 1024:.2f} MB) | {cats_p} categories, {assets_p} assets")


if __name__ == "__main__":
    main()
