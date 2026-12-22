**English** | [简体中文](README_CN.md)

# StagePlot-Remake

> High-definition remastered and continuously expanded StagePlot image assets in tribute to the creator of StagePlotPro.  
> Built and maintained by **[RS Live Technologies](https://rslive.tech/en/open-source)**.

**[GitHub Repository](https://github.com/rslivetech/StagePlot-Remake)** · **[RS Live Open Source](https://rslive.tech/en/open-source)** · **[Online Gallery](https://rslivetech.github.io/StagePlot-Remake/)** · **[Latest Releases](https://github.com/rslivetech/StagePlot-Remake/releases/latest)**

---

## About RS Live Technologies

This open-source asset library is produced and maintained by **[RS Live Technologies](https://rslive.tech/)** — *We make lives.*

- **GitHub Repository**: [github.com/rslivetech/StagePlot-Remake](https://github.com/rslivetech/StagePlot-Remake)
- **RS Live Open Source**: [rslive.tech/en/open-source](https://rslive.tech/en/open-source) ([中文页](https://rslive.tech/zh-Hans/open-source))

---

## Memorial & Purpose

**StagePlotPro** was a beloved, classic tool among live-sound engineers, musicians, and touring production crews, celebrated for its clean, intuitive, and unmistakable icon style that supported countless stages around the world.

Unfortunately, according to discussions in the live-sound community, its solo developer **Albert Francis** may have passed away (see the [r/livesound community thread](https://www.reddit.com/r/livesound/comments/1700war/is_stageplotpro_dead/)), and official purchase and support channels have been discontinued—making this classic tool increasingly difficult to access and maintain. May he rest in peace.

Created by **[RS Live Technologies](https://rslive.tech/en/open-source)**, this project honors his contribution to live production by:

- **High-Definition Remastering**: Deduplicating, refining alpha transparency, and remastering the classic StagePlot icons in high definition while staying faithful to their familiar visual language and proportions.
- **Ongoing Modern Expansion**: Continuously adding contemporary live-production assets—digital mixing consoles, stageboxes, networked audio devices, fiber/power connectors, stage monitors, personal mixers, synthesizers, and effects processors.
- **Community Continuity**: Enabling engineers and production teams who love the classic StagePlot aesthetic to keep using familiar, crisp, consistent assets inside **draw.io (diagrams.net)** and any other stage-plotting workflow.

---

## Asset Overview & Online Preview

The `remake/` directory contains only approved, transparent-background high-definition PNG assets:

- **29 Categories**
- **454 High-Definition Transparent PNG Assets** (musicians, acoustic & electric instruments, percussion, keyboards & synthesizers, microphones & stands, monitors & IEMs, digital consoles & FX, I/O & connectors, international power & distro, stage structures & racks, and more)

### Online Asset Gallery (GitHub Pages)

This repository includes a static gallery (`index.html`) designed with the **RS Live Technologies** design system, hosted via **GitHub Pages**. You can browse all 454 assets, filter by category, search by name, switch between light paper and dark stage preview surfaces (great for inspecting alpha transparency!), and download individual full-resolution PNGs.

To enable GitHub Pages on your fork or repository: go to **Settings → Pages → Build and deployment → Source** and select **GitHub Actions**.

---

## Using with draw.io (diagrams.net)

Every new tag push automatically triggers GitHub Actions to package all assets in `remake/` into **draw.io custom libraries** (`.xml` per category, a combined all-in-one `.xml`, and `.zip` bundles) and publish them to **GitHub Releases**.

### How to Import

1. Open the **[Releases](https://github.com/rslivetech/StagePlot-Remake/releases/latest)** page and download the latest `.zip` archive:
   - `StagePlot-Remake-drawio-webp-<tag>.zip` — crisp 512px WebP libraries (lightweight & fast; includes 29 category `.xml` files and `All-StagePlot-Remake.xml`).
   - `StagePlot-Remake-drawio-png-<tag>.zip` — 384px transparent PNG libraries (maximum compatibility for PDF/SVG export and older viewers; includes 29 category `.xml` files and `All-StagePlot-Remake.xml`).
2. Extract the archive and open **draw.io** (web at [app.diagrams.net](https://app.diagrams.net) or desktop).
3. Go to **File → Open Library → Device** and select the `.xml` library file(s) you need.

> You can also download raw transparent PNGs directly from `remake/<category>/*.png` for use in Keynote, Illustrator, Figma, or any stage-plot tool.

---

## Repository Structure

```text
.
├── remake/                              # 454 approved transparent PNG assets (29 categories)
├── index.html                           # Static asset gallery hosted on GitHub Pages
├── .github/
│   ├── scripts/
│   │   ├── build_drawio_libraries.py    # draw.io library packaging script
│   │   └── build_pages.py               # GitHub Pages manifest & thumbnail builder
│   └── workflows/
│       ├── release-drawio.yml           # Tag-triggered draw.io GitHub Release workflow
│       └── deploy-pages.yml             # Push-triggered GitHub Pages deployment workflow
├── LICENSE                              # MIT License
├── README.md                            # English README (default)
└── README_CN.md                         # Simplified Chinese README
```

---

## Automated Releases

Pushing a new Git tag runs the release workflow, which:

1. Packages all 29 categories of PNG assets into standard `<mxlibrary>` `.xml` files and release `.zip` archives;
2. Automatically uses the tag commit's **subject line** as the Release title and the **commit body** as the Release description;
3. Creates or updates the GitHub Release and attaches both `.zip` bundles.

```bash
git commit -m "v1.0.0: Initial HD remaster release" -m "454 approved stage plot assets across 29 categories."
git tag v1.0.0
git push origin main --tags
```

---

## License

Released under the **[MIT License](LICENSE)** — **commercial use, modification, and redistribution are permitted**, provided the original copyright and license notice are retained.
