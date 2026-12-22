#!/usr/bin/env python3
"""Build GitHub Pages site bundle: manifest JSON + optional fast WebP thumbnails."""

from __future__ import annotations

import argparse
import json
import re
import shutil
import struct
from pathlib import Path

CATEGORY_META: dict[str, tuple[str, str]] = {
    "agt": ("Acoustic Guitar", "原声吉他"),
    "artist": ("Artists & Musicians", "乐手 / 人物"),
    "bass": ("Bass & Amps", "贝斯与音箱"),
    "choir": ("Choir & Risers", "合唱组"),
    "device": ("Devices & FX", "调音台与音频设备"),
    "dj": ("DJ Gear", "DJ 设备"),
    "drum": ("Drums & Kits", "鼓组"),
    "egt": ("Electric Guitar & Amps", "电吉他与音箱"),
    "equipment": ("Stage Equipment & Racks", "舞台设备与机柜"),
    "gt_stand": ("Guitar Stands", "吉他支架"),
    "io": ("I/O, Cables & Connectors", "接口与连接器"),
    "keyborad": ("Keyboards & Organs", "键盘与风琴"),
    "mic": ("Microphones", "话筒"),
    "mic_stand": ("Mic Stands", "话筒支架"),
    "monitor": ("Stage Monitors & IEM", "返听与耳返"),
    "music_stand": ("Music Stands", "乐谱架"),
    "pedal": ("Effect Pedals", "效果器踏板"),
    "percussion": ("Percussion", "打击乐器"),
    "piano": ("Pianos", "钢琴"),
    "pluck": ("Plucked Strings", "弹拨与民乐"),
    "power": ("Power & Distro", "电源与配电"),
    "saxphone": ("Saxophones", "萨克斯风"),
    "seat": ("Seats & Stools", "座椅与琴凳"),
    "singer": ("Singers", "歌手"),
    "speaker": ("PA Speakers", "主扩音箱"),
    "string": ("Bowed Strings", "弦乐器"),
    "synth": ("Synthesizers", "合成器"),
    "table": ("Tables & Platforms", "桌台与讲台"),
    "wind": ("Wind Instruments", "管乐器"),
}

MANIFEST_START = "<!-- __MANIFEST_START__ -->"
MANIFEST_END = "<!-- __MANIFEST_END__ -->"


def clean_title(stem: str) -> str:
    return re.sub(r"_online$", "", stem)


def read_png_size(path: Path) -> tuple[int, int]:
    with path.open("rb") as f:
        header = f.read(24)
    if len(header) < 24 or header[:8] != b"\x89PNG\r\n\x1a\n":
        raise ValueError(f"Not a valid PNG: {path}")
    return struct.unpack(">II", header[16:24])


def build_manifest(remake_dir: Path, use_thumbs: bool) -> dict:
    categories_out = []
    items_out = []

    for cat_dir in sorted(p for p in remake_dir.iterdir() if p.is_dir()):
        pngs = sorted(cat_dir.glob("*.png"), key=lambda p: p.name.lower())
        if not pngs:
            continue
        en_name, zh_name = CATEGORY_META.get(
            cat_dir.name,
            (cat_dir.name.replace("_", " ").title(), cat_dir.name),
        )
        categories_out.append({
            "id": cat_dir.name,
            "en": en_name,
            "zh": zh_name,
            "count": len(pngs),
        })
        for png in pngs:
            w, h = read_png_size(png)
            rel_path = f"remake/{cat_dir.name}/{png.name}"
            item = {
                "c": cat_dir.name,
                "t": clean_title(png.stem),
                "f": png.name,
                "p": rel_path,
                "w": w,
                "h": h,
                "b": png.stat().st_size,
            }
            if use_thumbs:
                item["th"] = f"_thumbs/{cat_dir.name}/{png.stem}.webp"
            items_out.append(item)

    return {
        "categories": categories_out,
        "items": items_out,
        "totalCount": len(items_out),
        "totalCategories": len(categories_out),
        "totalBytes": sum(i["b"] for i in items_out),
    }


def inject_manifest(html_path: Path, manifest: dict) -> None:
    html = html_path.read_text(encoding="utf-8")
    payload = json.dumps(manifest, ensure_ascii=False, separators=(",", ":"))
    block = f'{MANIFEST_START}\n  <script id="asset-manifest" type="application/json">{payload}</script>\n  {MANIFEST_END}'
    pattern = re.compile(
        re.escape(MANIFEST_START) + r".*?" + re.escape(MANIFEST_END),
        flags=re.DOTALL,
    )
    if not pattern.search(html):
        raise ValueError(f"Manifest markers not found in {html_path}")
    updated = pattern.sub(lambda _: block, html, count=1)
    html_path.write_text(updated, encoding="utf-8")


def generate_thumbs(remake_dir: Path, thumbs_dir: Path, max_px: int, quality: int) -> int:
    import os
    from concurrent.futures import ThreadPoolExecutor
    from PIL import Image

    resampling = getattr(Image, "Resampling", Image).LANCZOS
    tasks: list[tuple[Path, Path]] = []
    for cat_dir in sorted(p for p in remake_dir.iterdir() if p.is_dir()):
        for png in sorted(cat_dir.glob("*.png"), key=lambda p: p.name.lower()):
            out_path = thumbs_dir / cat_dir.name / f"{png.stem}.webp"
            out_path.parent.mkdir(parents=True, exist_ok=True)
            tasks.append((png, out_path))

    def _one(pair: tuple[Path, Path]) -> None:
        png, out_path = pair
        with Image.open(png) as im:
            im = im.convert("RGBA")
            if max(im.size) > max_px:
                im.thumbnail((max_px, max_px), resampling)
            im.save(out_path, format="WEBP", quality=quality, method=4)

    workers = max(2, min(8, os.cpu_count() or 4))
    with ThreadPoolExecutor(max_workers=workers) as pool:
        list(pool.map(_one, tasks))
    return len(tasks)


def parse_args() -> argparse.Namespace:
    p = argparse.ArgumentParser(description="Build StagePlot-Remake GitHub Pages gallery.")
    p.add_argument("--remake-dir", type=Path, default=Path("remake"))
    p.add_argument("--html", type=Path, default=Path("index.html"))
    p.add_argument("--inject-only", action="store_true", help="Only update embedded manifest inside index.html.")
    p.add_argument("--out-dir", type=Path, default=Path("_site"), help="Output directory for Pages deployment.")
    p.add_argument("--thumb-size", type=int, default=420)
    p.add_argument("--thumb-quality", type=int, default=80)
    return p.parse_args()


def main() -> None:
    args = parse_args()
    if args.inject_only:
        manifest = build_manifest(args.remake_dir, use_thumbs=False)
        inject_manifest(args.html, manifest)
        print(
            f"Injected manifest into {args.html}: "
            f"{manifest['totalCategories']} categories, {manifest['totalCount']} assets "
            f"({manifest['totalBytes'] / 1024 / 1024:.2f} MB total)."
        )
        return

    out_dir = args.out_dir
    if out_dir.exists():
        shutil.rmtree(out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)

    # Generate fast WebP thumbnails for instant gallery browsing
    thumb_count = generate_thumbs(
        args.remake_dir, out_dir / "_thumbs", args.thumb_size, args.thumb_quality
    )
    thumb_bytes = sum(p.stat().st_size for p in (out_dir / "_thumbs").rglob("*.webp"))
    print(f"Generated {thumb_count} WebP thumbnails ({thumb_bytes / 1024 / 1024:.2f} MB).")

    # Copy full-resolution remake/ PNGs for lightbox view and direct download
    shutil.copytree(args.remake_dir, out_dir / "remake")

    # Copy and inject updated manifest referencing thumbnails into _site/index.html
    out_html = out_dir / "index.html"
    shutil.copy2(args.html, out_html)
    manifest = build_manifest(args.remake_dir, use_thumbs=True)
    inject_manifest(out_html, manifest)

    # Disable Jekyll processing on GitHub Pages
    (out_dir / ".nojekyll").write_text("", encoding="utf-8")

    # Copy license & READMEs for direct reference links
    for extra in ("LICENSE", "README.md", "README_CN.md"):
        src = Path(extra)
        if src.exists():
            shutil.copy2(src, out_dir / extra)

    print(
        f"Built GitHub Pages site at {out_dir}: "
        f"{manifest['totalCategories']} categories, {manifest['totalCount']} assets."
    )


if __name__ == "__main__":
    main()
