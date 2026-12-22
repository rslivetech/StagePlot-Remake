#!/usr/bin/env python3
"""Build GitHub Pages site bundle: gallery, WebP thumbnails, draw.io libraries & config JSON."""

from __future__ import annotations

import argparse
import base64
import io
import json
import os
import re
import shutil
import struct
import time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from urllib.parse import quote

PAGES_BASE_URL = "https://rslivetech.github.io/StagePlot-Remake"
DEFAULT_CANVAS_MAX = 120

CATEGORY_META: dict[str, tuple[str, str]] = {
    "agt": ("Acoustic Guitar", "原声吉他"),
    "artist": ("Artists and Musicians", "乐手 / 人物"),
    "bass": ("Bass and Amps", "贝斯与音箱"),
    "choir": ("Choir and Risers", "合唱组"),
    "device": ("Devices and FX", "调音台与音频设备"),
    "dj": ("DJ Gear", "DJ 设备"),
    "drum": ("Drums and Kits", "鼓组"),
    "egt": ("Electric Guitar and Amps", "电吉他与音箱"),
    "equipment": ("Stage Equipment and Racks", "舞台设备与机柜"),
    "gt_stand": ("Guitar Stands", "吉他支架"),
    "io": ("IO, Cables and Connectors", "接口与连接器"),
    "keyborad": ("Keyboards and Organs", "键盘与风琴"),
    "mic": ("Microphones", "话筒"),
    "mic_stand": ("Mic Stands", "话筒支架"),
    "monitor": ("Stage Monitors and IEM", "返听与耳返"),
    "music_stand": ("Music Stands", "乐谱架"),
    "pedal": ("Effect Pedals", "效果器踏板"),
    "percussion": ("Percussion", "打击乐器"),
    "piano": ("Pianos", "钢琴"),
    "pluck": ("Plucked Strings", "弹拨与民乐"),
    "power": ("Power and Distro", "电源与配电"),
    "saxphone": ("Saxophones", "萨克斯风"),
    "seat": ("Seats and Stools", "座椅与琴凳"),
    "singer": ("Singers", "歌手"),
    "speaker": ("PA Speakers", "主扩音箱"),
    "string": ("Bowed Strings", "弦乐器"),
    "synth": ("Synthesizers", "合成器"),
    "table": ("Tables and Platforms", "桌台与讲台"),
    "wind": ("Wind Instruments", "管乐器"),
}

MANIFEST_START = "<!-- __MANIFEST_START__ -->"
MANIFEST_END = "<!-- __MANIFEST_END__ -->"


def clean_title(stem: str) -> str:
    return re.sub(r"_online$", "", stem)


def library_filename(en_name: str) -> str:
    slug = re.sub(r"[^A-Za-z0-9]+", "-", en_name).strip("-")
    return f"{slug}.xml"


def preview_filename(en_name: str) -> str:
    slug = re.sub(r"[^A-Za-z0-9]+", "-", en_name).strip("-")
    return f"{slug}.png"


def canvas_dimensions(width: int, height: int, max_dim: int = DEFAULT_CANVAS_MAX) -> tuple[int, int]:
    if width <= 0 or height <= 0:
        return (max_dim, max_dim)
    scale = min(max_dim / width, max_dim / height)
    return max(1, round(width * scale)), max(1, round(height * scale))


def read_png_size(path: Path) -> tuple[int, int]:
    with path.open("rb") as f:
        header = f.read(24)
    if len(header) < 24 or header[:8] != b"\x89PNG\r\n\x1a\n":
        raise ValueError(f"Not a valid PNG: {path}")
    return struct.unpack(">II", header[16:24])


def build_drawio_urls(categories: list[dict], base_url: str = PAGES_BASE_URL) -> tuple[str, dict]:
    """Build one-click draw.io web ?clibs= URL and Settings->Configuration JSON."""
    clibs_parts = []
    entries = []
    root = base_url.rstrip("/")
    for cat in categories:
        filename = library_filename(cat["en"])
        raw_url = f"{root}/drawio/{quote(filename)}"
        preview_url = f"{root}/drawio/previews/{quote(preview_filename(cat['en']))}"
        clibs_parts.append(f"U{quote(raw_url, safe='')}")
        entries.append({
            "id": f"stageplot.{cat['id']}",
            "preview": preview_url,
            "title": {"main": cat["en"]},
            "libs": [{
                "title": {"main": cat["en"]},
                "url": raw_url,
            }],
        })
    clibs_url = f"https://app.diagrams.net/?clibs={';'.join(clibs_parts)}"
    config_obj = {
        "libraries": [{
            "title": {"main": "StagePlot-Remake"},
            "entries": entries,
        }],
    }
    return clibs_url, config_obj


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
        "pagesBaseUrl": PAGES_BASE_URL,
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


def render_category_preview(images: list, out_path: Path, resampling) -> None:
    """Render a transparent PNG contact sheet preview for draw.io's More Shapes dialog."""
    from PIL import Image

    if not images:
        return

    # Evenly sample up to 24 representative icons so large categories stay crisp
    max_items = 24
    if len(images) > max_items:
        idxs = [round(i * (len(images) - 1) / (max_items - 1)) for i in range(max_items)]
        chosen = [images[i] for i in idxs]
    else:
        chosen = images

    n = len(chosen)
    if n == 1:
        cols, rows, width, height = 1, 1, 480, 240
    elif n <= 4:
        cols, rows, width, height = n, 1, 800, 240
    elif n <= 6:
        cols, rows, width, height = n, 1, 960, 220
    elif n <= 12:
        cols, rows, width, height = 6, 2, 960, 360
    elif n <= 18:
        cols, rows, width, height = 6, 3, 960, 480
    else:
        cols, rows, width, height = 8, 3, 960, 400

    margin_x, margin_y = 24, 18
    gap_x, gap_y = 14, 14
    cell_w = max(1, (width - 2 * margin_x - (cols - 1) * gap_x) // cols)
    cell_h = max(1, (height - 2 * margin_y - (rows - 1) * gap_y) // rows)

    canvas = Image.new("RGBA", (width, height), (0, 0, 0, 0))
    for i, im in enumerate(chosen):
        r, c = divmod(i, cols)
        # Center incomplete last row horizontally for balanced composition
        items_in_row = min(cols, n - r * cols)
        row_total_w = items_in_row * cell_w + (items_in_row - 1) * gap_x
        row_start_x = (width - row_total_w) // 2
        x0 = row_start_x + c * (cell_w + gap_x)
        y0 = margin_y + r * (cell_h + gap_y)

        tile = im.copy()
        tile.thumbnail((cell_w, cell_h), resampling)
        px = x0 + (cell_w - tile.width) // 2
        py = y0 + (cell_h - tile.height) // 2
        canvas.alpha_composite(tile, (px, py))

    out_path.parent.mkdir(parents=True, exist_ok=True)
    canvas.save(out_path, format="PNG", compress_level=6)


def generate_og_image(remake_dir: Path, out_path: Path) -> None:
    """Render a 1200x630 Warm Rigor Open Graph collage card with zero font dependencies."""
    from PIL import Image, ImageDraw

    resampling = getattr(Image, "Resampling", Image).LANCZOS
    w, h = 1200, 630
    bg = Image.new("RGBA", (w, h), (250, 247, 241, 255))  # #FAF7F1 cold-press paper
    draw = ImageDraw.Draw(bg)

    # Subtle Warm Rigor hairline border & cobalt/terracotta accent bar
    draw.rectangle((0, 0, w, 10), fill=(22, 70, 148, 255))        # #164694 cobalt
    draw.rectangle((w - 220, 0, w, 10), fill=(200, 90, 63, 255))  # #C85A3F terracotta
    draw.rounded_rectangle((36, 36, w - 36, h - 36), radius=24, outline=(26, 34, 48, 24), width=2)

    featured_cats = [
        "agt", "egt", "bass", "drum",
        "keyborad", "synth", "device", "monitor",
        "mic", "speaker", "piano", "percussion",
    ]
    samples: list[Path] = []
    for cat in featured_cats:
        cat_dir = remake_dir / cat
        if not cat_dir.is_dir():
            continue
        pngs = sorted(cat_dir.glob("*.png"), key=lambda p: p.name.lower())
        if pngs:
            # Pick a visually balanced middle asset from each category
            samples.append(pngs[len(pngs) // 2])

    cols, rows = 4, 3
    mx, my = 80, 64
    gx, gy = 30, 24
    cell_w = (w - 2 * mx - (cols - 1) * gx) // cols
    cell_h = (h - 2 * my - (rows - 1) * gy) // rows

    for i, png in enumerate(samples[: cols * rows]):
        r, c = divmod(i, cols)
        x0 = mx + c * (cell_w + gx)
        y0 = my + r * (cell_h + gy)
        draw.rounded_rectangle((x0, y0, x0 + cell_w, y0 + cell_h), radius=16, fill=(255, 253, 249, 255), outline=(26, 34, 48, 20), width=1)
        with Image.open(png) as src:
            tile = src.convert("RGBA")
            tile.thumbnail((cell_w - 28, cell_h - 24), resampling)
            px = x0 + (cell_w - tile.width) // 2
            py = y0 + (cell_h - tile.height) // 2
            bg.alpha_composite(tile, (px, py))

    out_path.parent.mkdir(parents=True, exist_ok=True)
    bg.convert("RGB").save(out_path, format="PNG", compress_level=6)


def generate_thumbs_and_drawio(
    remake_dir: Path,
    thumbs_dir: Path,
    drawio_dir: Path,
    thumb_max_px: int,
    thumb_quality: int,
    drawio_max_px: int = 512,
    drawio_quality: int = 85,
) -> tuple[int, int]:
    """Decode each PNG once to generate gallery WebP thumbnails, draw.io XML libraries, and preview PNGs."""
    from PIL import Image

    t0 = time.monotonic()
    resampling = getattr(Image, "Resampling", Image).LANCZOS
    workers = max(2, min(8, os.cpu_count() or 4))
    drawio_dir.mkdir(parents=True, exist_ok=True)
    previews_dir = drawio_dir / "previews"
    previews_dir.mkdir(parents=True, exist_ok=True)
    cat_dirs = sorted(p for p in remake_dir.iterdir() if p.is_dir())
    thumb_total = 0
    lib_total = 0

    def _process_one(args_tuple: tuple[Path, Path]) -> tuple[str, dict, Image.Image]:
        png, out_thumb = args_tuple
        with Image.open(png) as src:
            img = src.convert("RGBA")
            orig_w, orig_h = img.size

            # 1. Draw.IO 512px WebP entry
            im_lib = img
            if max(orig_w, orig_h) > drawio_max_px:
                im_lib = img.copy()
                im_lib.thumbnail((drawio_max_px, drawio_max_px), resampling)
            buf_lib = io.BytesIO()
            im_lib.save(buf_lib, format="WEBP", quality=drawio_quality, method=4)
            cw, ch = canvas_dimensions(orig_w, orig_h, DEFAULT_CANVAS_MAX)
            entry = {
                "data": f"data:image/webp;base64,{base64.b64encode(buf_lib.getvalue()).decode('ascii')}",
                "w": cw,
                "h": ch,
                "title": clean_title(png.stem),
                "aspect": "fixed",
            }

            # 2. Gallery 420px WebP thumbnail
            out_thumb.parent.mkdir(parents=True, exist_ok=True)
            im_th = im_lib
            if max(im_lib.size) > thumb_max_px:
                im_th = im_lib.copy()
                im_th.thumbnail((thumb_max_px, thumb_max_px), resampling)
            im_th.save(out_thumb, format="WEBP", quality=thumb_quality, method=4)

            # Keep a compact copy (max 240px) for the More Shapes preview contact sheet
            im_prev = im_th.copy()
            if max(im_prev.size) > 240:
                im_prev.thumbnail((240, 240), resampling)

        return png.name, entry, im_prev

    with ThreadPoolExecutor(max_workers=workers) as pool:
        for cat_dir in cat_dirs:
            pngs = sorted(cat_dir.glob("*.png"), key=lambda p: p.name.lower())
            if not pngs:
                continue
            en_name, _ = CATEGORY_META.get(
                cat_dir.name,
                (cat_dir.name.replace("_", " ").title(), cat_dir.name),
            )
            tasks = [(p, thumbs_dir / cat_dir.name / f"{p.stem}.webp") for p in pngs]
            results = list(pool.map(_process_one, tasks))
            results.sort(key=lambda r: r[0].lower())
            entries = [r[1] for r in results]
            preview_imgs = [r[2] for r in results]

            payload = json.dumps(entries, ensure_ascii=False, separators=(",", ":"))
            (drawio_dir / library_filename(en_name)).write_text(
                f"<mxlibrary>{payload}</mxlibrary>\n", encoding="utf-8"
            )
            render_category_preview(preview_imgs, previews_dir / preview_filename(en_name), resampling)
            thumb_total += len(pngs)
            lib_total += 1
            print(f"  [{lib_total:02d}] {en_name}: {len(pngs)} assets ({time.monotonic() - t0:.1f}s)", flush=True)

    return thumb_total, lib_total


def parse_args() -> argparse.Namespace:
    p = argparse.ArgumentParser(description="Build StagePlot-Remake GitHub Pages gallery & draw.io URL libraries.")
    p.add_argument("--remake-dir", type=Path, default=Path("remake"))
    p.add_argument("--html", type=Path, default=Path("index.html"))
    p.add_argument("--inject-only", action="store_true", help="Only update embedded manifest inside index.html.")
    p.add_argument("--print-drawio-config", action="store_true", help="Print clibs URL and drawio-config.json.")
    p.add_argument("--out-dir", type=Path, default=Path("_site"), help="Output directory for Pages deployment.")
    p.add_argument("--thumb-size", type=int, default=420)
    p.add_argument("--thumb-quality", type=int, default=80)
    p.add_argument("--base-url", type=str, default=PAGES_BASE_URL)
    return p.parse_args()


def main() -> None:
    args = parse_args()
    if args.print_drawio_config:
        manifest = build_manifest(args.remake_dir, use_thumbs=False)
        clibs_url, config_obj = build_drawio_urls(manifest["categories"], args.base_url)
        print(f"CLIBS_URL_LEN={len(clibs_url)}")
        print(clibs_url)
        print("--- CONFIG ---")
        print(json.dumps(config_obj, indent=2, ensure_ascii=False))
        return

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

    # Single-pass build: gallery WebP thumbnails + 29 per-category draw.io XML libraries
    drawio_dir = out_dir / "drawio"
    thumb_count, lib_count = generate_thumbs_and_drawio(
        args.remake_dir, out_dir / "_thumbs", drawio_dir, args.thumb_size, args.thumb_quality
    )
    thumb_bytes = sum(p.stat().st_size for p in (out_dir / "_thumbs").rglob("*.webp"))
    drawio_bytes = sum(p.stat().st_size for p in drawio_dir.rglob("*.xml"))
    print(
        f"Generated {thumb_count} thumbnails ({thumb_bytes / 1024 / 1024:.2f} MB) "
        f"and {lib_count} draw.io libraries ({drawio_bytes / 1024 / 1024:.2f} MB).",
        flush=True,
    )

    # Write drawio-config.json for Settings -> Configuration sync
    manifest = build_manifest(args.remake_dir, use_thumbs=True)
    _, config_obj = build_drawio_urls(manifest["categories"], args.base_url)
    (drawio_dir / "drawio-config.json").write_text(
        json.dumps(config_obj, indent=2, ensure_ascii=False) + "\n", encoding="utf-8"
    )

    # Generate Open Graph preview card + static SEO files (robots.txt & sitemap.xml)
    generate_og_image(args.remake_dir, out_dir / "og-image.png")
    canonical = args.base_url.rstrip("/") + "/"
    (out_dir / "robots.txt").write_text(
        f"User-agent: *\nAllow: /\nSitemap: {canonical}sitemap.xml\n", encoding="utf-8"
    )
    (out_dir / "sitemap.xml").write_text(
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
        f"  <url>\n    <loc>{canonical}</loc>\n  </url>\n"
        "</urlset>\n",
        encoding="utf-8",
    )

    # Copy full-resolution remake/ PNGs for lightbox view and direct download
    shutil.copytree(args.remake_dir, out_dir / "remake")

    # Copy and inject updated manifest referencing thumbnails into _site/index.html
    out_html = out_dir / "index.html"
    shutil.copy2(args.html, out_html)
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
        f"{manifest['totalCategories']} categories, {manifest['totalCount']} assets.",
        flush=True,
    )


if __name__ == "__main__":
    main()
