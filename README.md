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

All **29 category libraries** (`512px` lightweight WebP `<mxlibrary>` `.xml` files) are automatically published to **GitHub Pages** on every push to `main` alongside an official `drawio-config.json`, and every new tag push also publishes offline `.zip` bundles to **GitHub Releases**.

> **Why separate category libraries?** A single draw.io `.xml` library file can only display a flat list of icons—it cannot create collapsible folders. The two recommended methods below load all 29 categories as individual collapsible sections in your sidebar.

### Method 1 (Recommended · Web): One-Click Open in draw.io

Click the link below to open **app.diagrams.net** with all **29 collapsible category panels** loaded directly from GitHub Pages (no download required):

**[Open All 29 Categories in draw.io →](https://app.diagrams.net/?clibs=Uhttps%3A%2F%2Frslivetech.github.io%2FStagePlot-Remake%2Fdrawio%2FAcoustic-Guitar.xml;Uhttps%3A%2F%2Frslivetech.github.io%2FStagePlot-Remake%2Fdrawio%2FArtists-and-Musicians.xml;Uhttps%3A%2F%2Frslivetech.github.io%2FStagePlot-Remake%2Fdrawio%2FBass-and-Amps.xml;Uhttps%3A%2F%2Frslivetech.github.io%2FStagePlot-Remake%2Fdrawio%2FChoir-and-Risers.xml;Uhttps%3A%2F%2Frslivetech.github.io%2FStagePlot-Remake%2Fdrawio%2FDevices-and-FX.xml;Uhttps%3A%2F%2Frslivetech.github.io%2FStagePlot-Remake%2Fdrawio%2FDJ-Gear.xml;Uhttps%3A%2F%2Frslivetech.github.io%2FStagePlot-Remake%2Fdrawio%2FDrums-and-Kits.xml;Uhttps%3A%2F%2Frslivetech.github.io%2FStagePlot-Remake%2Fdrawio%2FElectric-Guitar-and-Amps.xml;Uhttps%3A%2F%2Frslivetech.github.io%2FStagePlot-Remake%2Fdrawio%2FStage-Equipment-and-Racks.xml;Uhttps%3A%2F%2Frslivetech.github.io%2FStagePlot-Remake%2Fdrawio%2FGuitar-Stands.xml;Uhttps%3A%2F%2Frslivetech.github.io%2FStagePlot-Remake%2Fdrawio%2FIO-Cables-and-Connectors.xml;Uhttps%3A%2F%2Frslivetech.github.io%2FStagePlot-Remake%2Fdrawio%2FKeyboards-and-Organs.xml;Uhttps%3A%2F%2Frslivetech.github.io%2FStagePlot-Remake%2Fdrawio%2FMicrophones.xml;Uhttps%3A%2F%2Frslivetech.github.io%2FStagePlot-Remake%2Fdrawio%2FMic-Stands.xml;Uhttps%3A%2F%2Frslivetech.github.io%2FStagePlot-Remake%2Fdrawio%2FStage-Monitors-and-IEM.xml;Uhttps%3A%2F%2Frslivetech.github.io%2FStagePlot-Remake%2Fdrawio%2FMusic-Stands.xml;Uhttps%3A%2F%2Frslivetech.github.io%2FStagePlot-Remake%2Fdrawio%2FEffect-Pedals.xml;Uhttps%3A%2F%2Frslivetech.github.io%2FStagePlot-Remake%2Fdrawio%2FPercussion.xml;Uhttps%3A%2F%2Frslivetech.github.io%2FStagePlot-Remake%2Fdrawio%2FPianos.xml;Uhttps%3A%2F%2Frslivetech.github.io%2FStagePlot-Remake%2Fdrawio%2FPlucked-Strings.xml;Uhttps%3A%2F%2Frslivetech.github.io%2FStagePlot-Remake%2Fdrawio%2FPower-and-Distro.xml;Uhttps%3A%2F%2Frslivetech.github.io%2FStagePlot-Remake%2Fdrawio%2FSaxophones.xml;Uhttps%3A%2F%2Frslivetech.github.io%2FStagePlot-Remake%2Fdrawio%2FSeats-and-Stools.xml;Uhttps%3A%2F%2Frslivetech.github.io%2FStagePlot-Remake%2Fdrawio%2FSingers.xml;Uhttps%3A%2F%2Frslivetech.github.io%2FStagePlot-Remake%2Fdrawio%2FPA-Speakers.xml;Uhttps%3A%2F%2Frslivetech.github.io%2FStagePlot-Remake%2Fdrawio%2FBowed-Strings.xml;Uhttps%3A%2F%2Frslivetech.github.io%2FStagePlot-Remake%2Fdrawio%2FSynthesizers.xml;Uhttps%3A%2F%2Frslivetech.github.io%2FStagePlot-Remake%2Fdrawio%2FTables-and-Platforms.xml;Uhttps%3A%2F%2Frslivetech.github.io%2FStagePlot-Remake%2Fdrawio%2FWind-Instruments.xml)**

*Tip: You can also launch this link or copy the desktop config from the **[Online Gallery](https://rslivetech.github.io/StagePlot-Remake/)**.*

### Method 2 (Web & Desktop · Auto-Update): Configuration Sync

Add all 29 categories permanently under a dedicated **`StagePlot-Remake`** group inside **More Shapes**, automatically synced with the latest published libraries on GitHub Pages (works in both draw.io Desktop and Web):

1. Open **draw.io** and go to **Settings → Configuration...**.
2. In the top-right **View** dropdown, switch from `Editor` to **`JSON`**.
3. **Select all and replace the default `{}`** with the JSON from **[`drawio-config.json`](https://rslivetech.github.io/StagePlot-Remake/drawio/drawio-config.json)** (or expand the copyable block below). *If you already have custom settings instead of an empty `{}`, merge the `"libraries"` field into your existing JSON.*
4. Click **Apply**, reload/restart draw.io, then click **+ More Shapes...** at the bottom of the left sidebar and check the categories you need under **`StagePlot-Remake`**.

<details>
<summary>Show copyable <code>drawio-config.json</code></summary>

```json
{
  "libraries": [
    {
      "title": {
        "main": "StagePlot-Remake"
      },
      "entries": [
        {
          "id": "stageplot.agt",
          "preview": "https://rslivetech.github.io/StagePlot-Remake/drawio/previews/Acoustic-Guitar.png",
          "title": {
            "main": "Acoustic Guitar"
          },
          "libs": [
            {
              "title": {
                "main": "Acoustic Guitar"
              },
              "url": "https://rslivetech.github.io/StagePlot-Remake/drawio/Acoustic-Guitar.xml"
            }
          ]
        },
        {
          "id": "stageplot.artist",
          "preview": "https://rslivetech.github.io/StagePlot-Remake/drawio/previews/Artists-and-Musicians.png",
          "title": {
            "main": "Artists and Musicians"
          },
          "libs": [
            {
              "title": {
                "main": "Artists and Musicians"
              },
              "url": "https://rslivetech.github.io/StagePlot-Remake/drawio/Artists-and-Musicians.xml"
            }
          ]
        },
        {
          "id": "stageplot.bass",
          "preview": "https://rslivetech.github.io/StagePlot-Remake/drawio/previews/Bass-and-Amps.png",
          "title": {
            "main": "Bass and Amps"
          },
          "libs": [
            {
              "title": {
                "main": "Bass and Amps"
              },
              "url": "https://rslivetech.github.io/StagePlot-Remake/drawio/Bass-and-Amps.xml"
            }
          ]
        },
        {
          "id": "stageplot.choir",
          "preview": "https://rslivetech.github.io/StagePlot-Remake/drawio/previews/Choir-and-Risers.png",
          "title": {
            "main": "Choir and Risers"
          },
          "libs": [
            {
              "title": {
                "main": "Choir and Risers"
              },
              "url": "https://rslivetech.github.io/StagePlot-Remake/drawio/Choir-and-Risers.xml"
            }
          ]
        },
        {
          "id": "stageplot.device",
          "preview": "https://rslivetech.github.io/StagePlot-Remake/drawio/previews/Devices-and-FX.png",
          "title": {
            "main": "Devices and FX"
          },
          "libs": [
            {
              "title": {
                "main": "Devices and FX"
              },
              "url": "https://rslivetech.github.io/StagePlot-Remake/drawio/Devices-and-FX.xml"
            }
          ]
        },
        {
          "id": "stageplot.dj",
          "preview": "https://rslivetech.github.io/StagePlot-Remake/drawio/previews/DJ-Gear.png",
          "title": {
            "main": "DJ Gear"
          },
          "libs": [
            {
              "title": {
                "main": "DJ Gear"
              },
              "url": "https://rslivetech.github.io/StagePlot-Remake/drawio/DJ-Gear.xml"
            }
          ]
        },
        {
          "id": "stageplot.drum",
          "preview": "https://rslivetech.github.io/StagePlot-Remake/drawio/previews/Drums-and-Kits.png",
          "title": {
            "main": "Drums and Kits"
          },
          "libs": [
            {
              "title": {
                "main": "Drums and Kits"
              },
              "url": "https://rslivetech.github.io/StagePlot-Remake/drawio/Drums-and-Kits.xml"
            }
          ]
        },
        {
          "id": "stageplot.egt",
          "preview": "https://rslivetech.github.io/StagePlot-Remake/drawio/previews/Electric-Guitar-and-Amps.png",
          "title": {
            "main": "Electric Guitar and Amps"
          },
          "libs": [
            {
              "title": {
                "main": "Electric Guitar and Amps"
              },
              "url": "https://rslivetech.github.io/StagePlot-Remake/drawio/Electric-Guitar-and-Amps.xml"
            }
          ]
        },
        {
          "id": "stageplot.equipment",
          "preview": "https://rslivetech.github.io/StagePlot-Remake/drawio/previews/Stage-Equipment-and-Racks.png",
          "title": {
            "main": "Stage Equipment and Racks"
          },
          "libs": [
            {
              "title": {
                "main": "Stage Equipment and Racks"
              },
              "url": "https://rslivetech.github.io/StagePlot-Remake/drawio/Stage-Equipment-and-Racks.xml"
            }
          ]
        },
        {
          "id": "stageplot.gt_stand",
          "preview": "https://rslivetech.github.io/StagePlot-Remake/drawio/previews/Guitar-Stands.png",
          "title": {
            "main": "Guitar Stands"
          },
          "libs": [
            {
              "title": {
                "main": "Guitar Stands"
              },
              "url": "https://rslivetech.github.io/StagePlot-Remake/drawio/Guitar-Stands.xml"
            }
          ]
        },
        {
          "id": "stageplot.io",
          "preview": "https://rslivetech.github.io/StagePlot-Remake/drawio/previews/IO-Cables-and-Connectors.png",
          "title": {
            "main": "IO, Cables and Connectors"
          },
          "libs": [
            {
              "title": {
                "main": "IO, Cables and Connectors"
              },
              "url": "https://rslivetech.github.io/StagePlot-Remake/drawio/IO-Cables-and-Connectors.xml"
            }
          ]
        },
        {
          "id": "stageplot.keyborad",
          "preview": "https://rslivetech.github.io/StagePlot-Remake/drawio/previews/Keyboards-and-Organs.png",
          "title": {
            "main": "Keyboards and Organs"
          },
          "libs": [
            {
              "title": {
                "main": "Keyboards and Organs"
              },
              "url": "https://rslivetech.github.io/StagePlot-Remake/drawio/Keyboards-and-Organs.xml"
            }
          ]
        },
        {
          "id": "stageplot.mic",
          "preview": "https://rslivetech.github.io/StagePlot-Remake/drawio/previews/Microphones.png",
          "title": {
            "main": "Microphones"
          },
          "libs": [
            {
              "title": {
                "main": "Microphones"
              },
              "url": "https://rslivetech.github.io/StagePlot-Remake/drawio/Microphones.xml"
            }
          ]
        },
        {
          "id": "stageplot.mic_stand",
          "preview": "https://rslivetech.github.io/StagePlot-Remake/drawio/previews/Mic-Stands.png",
          "title": {
            "main": "Mic Stands"
          },
          "libs": [
            {
              "title": {
                "main": "Mic Stands"
              },
              "url": "https://rslivetech.github.io/StagePlot-Remake/drawio/Mic-Stands.xml"
            }
          ]
        },
        {
          "id": "stageplot.monitor",
          "preview": "https://rslivetech.github.io/StagePlot-Remake/drawio/previews/Stage-Monitors-and-IEM.png",
          "title": {
            "main": "Stage Monitors and IEM"
          },
          "libs": [
            {
              "title": {
                "main": "Stage Monitors and IEM"
              },
              "url": "https://rslivetech.github.io/StagePlot-Remake/drawio/Stage-Monitors-and-IEM.xml"
            }
          ]
        },
        {
          "id": "stageplot.music_stand",
          "preview": "https://rslivetech.github.io/StagePlot-Remake/drawio/previews/Music-Stands.png",
          "title": {
            "main": "Music Stands"
          },
          "libs": [
            {
              "title": {
                "main": "Music Stands"
              },
              "url": "https://rslivetech.github.io/StagePlot-Remake/drawio/Music-Stands.xml"
            }
          ]
        },
        {
          "id": "stageplot.pedal",
          "preview": "https://rslivetech.github.io/StagePlot-Remake/drawio/previews/Effect-Pedals.png",
          "title": {
            "main": "Effect Pedals"
          },
          "libs": [
            {
              "title": {
                "main": "Effect Pedals"
              },
              "url": "https://rslivetech.github.io/StagePlot-Remake/drawio/Effect-Pedals.xml"
            }
          ]
        },
        {
          "id": "stageplot.percussion",
          "preview": "https://rslivetech.github.io/StagePlot-Remake/drawio/previews/Percussion.png",
          "title": {
            "main": "Percussion"
          },
          "libs": [
            {
              "title": {
                "main": "Percussion"
              },
              "url": "https://rslivetech.github.io/StagePlot-Remake/drawio/Percussion.xml"
            }
          ]
        },
        {
          "id": "stageplot.piano",
          "preview": "https://rslivetech.github.io/StagePlot-Remake/drawio/previews/Pianos.png",
          "title": {
            "main": "Pianos"
          },
          "libs": [
            {
              "title": {
                "main": "Pianos"
              },
              "url": "https://rslivetech.github.io/StagePlot-Remake/drawio/Pianos.xml"
            }
          ]
        },
        {
          "id": "stageplot.pluck",
          "preview": "https://rslivetech.github.io/StagePlot-Remake/drawio/previews/Plucked-Strings.png",
          "title": {
            "main": "Plucked Strings"
          },
          "libs": [
            {
              "title": {
                "main": "Plucked Strings"
              },
              "url": "https://rslivetech.github.io/StagePlot-Remake/drawio/Plucked-Strings.xml"
            }
          ]
        },
        {
          "id": "stageplot.power",
          "preview": "https://rslivetech.github.io/StagePlot-Remake/drawio/previews/Power-and-Distro.png",
          "title": {
            "main": "Power and Distro"
          },
          "libs": [
            {
              "title": {
                "main": "Power and Distro"
              },
              "url": "https://rslivetech.github.io/StagePlot-Remake/drawio/Power-and-Distro.xml"
            }
          ]
        },
        {
          "id": "stageplot.saxphone",
          "preview": "https://rslivetech.github.io/StagePlot-Remake/drawio/previews/Saxophones.png",
          "title": {
            "main": "Saxophones"
          },
          "libs": [
            {
              "title": {
                "main": "Saxophones"
              },
              "url": "https://rslivetech.github.io/StagePlot-Remake/drawio/Saxophones.xml"
            }
          ]
        },
        {
          "id": "stageplot.seat",
          "preview": "https://rslivetech.github.io/StagePlot-Remake/drawio/previews/Seats-and-Stools.png",
          "title": {
            "main": "Seats and Stools"
          },
          "libs": [
            {
              "title": {
                "main": "Seats and Stools"
              },
              "url": "https://rslivetech.github.io/StagePlot-Remake/drawio/Seats-and-Stools.xml"
            }
          ]
        },
        {
          "id": "stageplot.singer",
          "preview": "https://rslivetech.github.io/StagePlot-Remake/drawio/previews/Singers.png",
          "title": {
            "main": "Singers"
          },
          "libs": [
            {
              "title": {
                "main": "Singers"
              },
              "url": "https://rslivetech.github.io/StagePlot-Remake/drawio/Singers.xml"
            }
          ]
        },
        {
          "id": "stageplot.speaker",
          "preview": "https://rslivetech.github.io/StagePlot-Remake/drawio/previews/PA-Speakers.png",
          "title": {
            "main": "PA Speakers"
          },
          "libs": [
            {
              "title": {
                "main": "PA Speakers"
              },
              "url": "https://rslivetech.github.io/StagePlot-Remake/drawio/PA-Speakers.xml"
            }
          ]
        },
        {
          "id": "stageplot.string",
          "preview": "https://rslivetech.github.io/StagePlot-Remake/drawio/previews/Bowed-Strings.png",
          "title": {
            "main": "Bowed Strings"
          },
          "libs": [
            {
              "title": {
                "main": "Bowed Strings"
              },
              "url": "https://rslivetech.github.io/StagePlot-Remake/drawio/Bowed-Strings.xml"
            }
          ]
        },
        {
          "id": "stageplot.synth",
          "preview": "https://rslivetech.github.io/StagePlot-Remake/drawio/previews/Synthesizers.png",
          "title": {
            "main": "Synthesizers"
          },
          "libs": [
            {
              "title": {
                "main": "Synthesizers"
              },
              "url": "https://rslivetech.github.io/StagePlot-Remake/drawio/Synthesizers.xml"
            }
          ]
        },
        {
          "id": "stageplot.table",
          "preview": "https://rslivetech.github.io/StagePlot-Remake/drawio/previews/Tables-and-Platforms.png",
          "title": {
            "main": "Tables and Platforms"
          },
          "libs": [
            {
              "title": {
                "main": "Tables and Platforms"
              },
              "url": "https://rslivetech.github.io/StagePlot-Remake/drawio/Tables-and-Platforms.xml"
            }
          ]
        },
        {
          "id": "stageplot.wind",
          "preview": "https://rslivetech.github.io/StagePlot-Remake/drawio/previews/Wind-Instruments.png",
          "title": {
            "main": "Wind Instruments"
          },
          "libs": [
            {
              "title": {
                "main": "Wind Instruments"
              },
              "url": "https://rslivetech.github.io/StagePlot-Remake/drawio/Wind-Instruments.xml"
            }
          ]
        }
      ]
    }
  ]
}
```

</details>

### Offline Bundles (Fallback)

1. Open the **[Releases](https://github.com/rslivetech/StagePlot-Remake/releases/latest)** page and download a `.zip` archive:
   - `StagePlot-Remake-drawio-webp-<tag>.zip` — crisp 512px WebP libraries (lightweight & fast; includes 29 category `.xml` files and `All-StagePlot-Remake.xml`).
   - `StagePlot-Remake-drawio-png-<tag>.zip` — 384px transparent PNG libraries (maximum compatibility for PDF/SVG export and older viewers; includes 29 category `.xml` files and `All-StagePlot-Remake.xml`).
2. Extract the archive, open **draw.io**, and go to **File → Open Library from → Device...** to multi-select the `.xml` library file(s) you need.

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
│   │   └── build_pages.py               # GitHub Pages gallery, thumbnails & draw.io library/config builder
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
