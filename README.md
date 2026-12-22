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

**[Open All 29 Categories in draw.io →](https://app.diagrams.net/?clibs=Uhttps%3A%2F%2Frslivetech.github.io%2FStagePlot-Remake%2Fdrawio%2FAcoustic%2520Guitar.xml;Uhttps%3A%2F%2Frslivetech.github.io%2FStagePlot-Remake%2Fdrawio%2FArtists%2520and%2520Musicians.xml;Uhttps%3A%2F%2Frslivetech.github.io%2FStagePlot-Remake%2Fdrawio%2FBass%2520and%2520Amps.xml;Uhttps%3A%2F%2Frslivetech.github.io%2FStagePlot-Remake%2Fdrawio%2FChoir%2520and%2520Risers.xml;Uhttps%3A%2F%2Frslivetech.github.io%2FStagePlot-Remake%2Fdrawio%2FDevices%2520and%2520FX.xml;Uhttps%3A%2F%2Frslivetech.github.io%2FStagePlot-Remake%2Fdrawio%2FDJ%2520Gear.xml;Uhttps%3A%2F%2Frslivetech.github.io%2FStagePlot-Remake%2Fdrawio%2FDrums%2520and%2520Kits.xml;Uhttps%3A%2F%2Frslivetech.github.io%2FStagePlot-Remake%2Fdrawio%2FElectric%2520Guitar%2520and%2520Amps.xml;Uhttps%3A%2F%2Frslivetech.github.io%2FStagePlot-Remake%2Fdrawio%2FStage%2520Equipment%2520and%2520Racks.xml;Uhttps%3A%2F%2Frslivetech.github.io%2FStagePlot-Remake%2Fdrawio%2FGuitar%2520Stands.xml;Uhttps%3A%2F%2Frslivetech.github.io%2FStagePlot-Remake%2Fdrawio%2FIO%252C%2520Cables%2520and%2520Connectors.xml;Uhttps%3A%2F%2Frslivetech.github.io%2FStagePlot-Remake%2Fdrawio%2FKeyboards%2520and%2520Organs.xml;Uhttps%3A%2F%2Frslivetech.github.io%2FStagePlot-Remake%2Fdrawio%2FMicrophones.xml;Uhttps%3A%2F%2Frslivetech.github.io%2FStagePlot-Remake%2Fdrawio%2FMic%2520Stands.xml;Uhttps%3A%2F%2Frslivetech.github.io%2FStagePlot-Remake%2Fdrawio%2FStage%2520Monitors%2520and%2520IEM.xml;Uhttps%3A%2F%2Frslivetech.github.io%2FStagePlot-Remake%2Fdrawio%2FMusic%2520Stands.xml;Uhttps%3A%2F%2Frslivetech.github.io%2FStagePlot-Remake%2Fdrawio%2FEffect%2520Pedals.xml;Uhttps%3A%2F%2Frslivetech.github.io%2FStagePlot-Remake%2Fdrawio%2FPercussion.xml;Uhttps%3A%2F%2Frslivetech.github.io%2FStagePlot-Remake%2Fdrawio%2FPianos.xml;Uhttps%3A%2F%2Frslivetech.github.io%2FStagePlot-Remake%2Fdrawio%2FPlucked%2520Strings.xml;Uhttps%3A%2F%2Frslivetech.github.io%2FStagePlot-Remake%2Fdrawio%2FPower%2520and%2520Distro.xml;Uhttps%3A%2F%2Frslivetech.github.io%2FStagePlot-Remake%2Fdrawio%2FSaxophones.xml;Uhttps%3A%2F%2Frslivetech.github.io%2FStagePlot-Remake%2Fdrawio%2FSeats%2520and%2520Stools.xml;Uhttps%3A%2F%2Frslivetech.github.io%2FStagePlot-Remake%2Fdrawio%2FSingers.xml;Uhttps%3A%2F%2Frslivetech.github.io%2FStagePlot-Remake%2Fdrawio%2FPA%2520Speakers.xml;Uhttps%3A%2F%2Frslivetech.github.io%2FStagePlot-Remake%2Fdrawio%2FBowed%2520Strings.xml;Uhttps%3A%2F%2Frslivetech.github.io%2FStagePlot-Remake%2Fdrawio%2FSynthesizers.xml;Uhttps%3A%2F%2Frslivetech.github.io%2FStagePlot-Remake%2Fdrawio%2FTables%2520and%2520Platforms.xml;Uhttps%3A%2F%2Frslivetech.github.io%2FStagePlot-Remake%2Fdrawio%2FWind%2520Instruments.xml)**

*Tip: You can also launch this link or copy the desktop config from the **[Online Gallery](https://rslivetech.github.io/StagePlot-Remake/)**.*

### Method 2 (Recommended · Desktop & Permanent Sync): Configuration Sync

Add all 29 categories permanently under a dedicated **`StagePlot-Remake`** group inside **More Shapes**, automatically synced with the latest published libraries on GitHub Pages (works in both draw.io Desktop and Web):

1. Open **draw.io** and go to **Extras → Configuration...** (or **Settings → Configuration...**).
2. Paste the JSON from **[`drawio-config.json`](https://rslivetech.github.io/StagePlot-Remake/drawio/drawio-config.json)** (or expand the copyable block below). *If you already have custom settings, merge the `"libraries"` entry instead of replacing your existing config.*
3. Click **Apply**, reload/restart draw.io, then click **+ More Shapes...** at the bottom of the left sidebar and check the categories you need under **`StagePlot-Remake`**.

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
          "title": {
            "main": "Acoustic Guitar"
          },
          "libs": [
            {
              "title": {
                "main": "Acoustic Guitar"
              },
              "url": "https://rslivetech.github.io/StagePlot-Remake/drawio/Acoustic%20Guitar.xml"
            }
          ]
        },
        {
          "id": "stageplot.artist",
          "title": {
            "main": "Artists and Musicians"
          },
          "libs": [
            {
              "title": {
                "main": "Artists and Musicians"
              },
              "url": "https://rslivetech.github.io/StagePlot-Remake/drawio/Artists%20and%20Musicians.xml"
            }
          ]
        },
        {
          "id": "stageplot.bass",
          "title": {
            "main": "Bass and Amps"
          },
          "libs": [
            {
              "title": {
                "main": "Bass and Amps"
              },
              "url": "https://rslivetech.github.io/StagePlot-Remake/drawio/Bass%20and%20Amps.xml"
            }
          ]
        },
        {
          "id": "stageplot.choir",
          "title": {
            "main": "Choir and Risers"
          },
          "libs": [
            {
              "title": {
                "main": "Choir and Risers"
              },
              "url": "https://rslivetech.github.io/StagePlot-Remake/drawio/Choir%20and%20Risers.xml"
            }
          ]
        },
        {
          "id": "stageplot.device",
          "title": {
            "main": "Devices and FX"
          },
          "libs": [
            {
              "title": {
                "main": "Devices and FX"
              },
              "url": "https://rslivetech.github.io/StagePlot-Remake/drawio/Devices%20and%20FX.xml"
            }
          ]
        },
        {
          "id": "stageplot.dj",
          "title": {
            "main": "DJ Gear"
          },
          "libs": [
            {
              "title": {
                "main": "DJ Gear"
              },
              "url": "https://rslivetech.github.io/StagePlot-Remake/drawio/DJ%20Gear.xml"
            }
          ]
        },
        {
          "id": "stageplot.drum",
          "title": {
            "main": "Drums and Kits"
          },
          "libs": [
            {
              "title": {
                "main": "Drums and Kits"
              },
              "url": "https://rslivetech.github.io/StagePlot-Remake/drawio/Drums%20and%20Kits.xml"
            }
          ]
        },
        {
          "id": "stageplot.egt",
          "title": {
            "main": "Electric Guitar and Amps"
          },
          "libs": [
            {
              "title": {
                "main": "Electric Guitar and Amps"
              },
              "url": "https://rslivetech.github.io/StagePlot-Remake/drawio/Electric%20Guitar%20and%20Amps.xml"
            }
          ]
        },
        {
          "id": "stageplot.equipment",
          "title": {
            "main": "Stage Equipment and Racks"
          },
          "libs": [
            {
              "title": {
                "main": "Stage Equipment and Racks"
              },
              "url": "https://rslivetech.github.io/StagePlot-Remake/drawio/Stage%20Equipment%20and%20Racks.xml"
            }
          ]
        },
        {
          "id": "stageplot.gt_stand",
          "title": {
            "main": "Guitar Stands"
          },
          "libs": [
            {
              "title": {
                "main": "Guitar Stands"
              },
              "url": "https://rslivetech.github.io/StagePlot-Remake/drawio/Guitar%20Stands.xml"
            }
          ]
        },
        {
          "id": "stageplot.io",
          "title": {
            "main": "IO, Cables and Connectors"
          },
          "libs": [
            {
              "title": {
                "main": "IO, Cables and Connectors"
              },
              "url": "https://rslivetech.github.io/StagePlot-Remake/drawio/IO%2C%20Cables%20and%20Connectors.xml"
            }
          ]
        },
        {
          "id": "stageplot.keyborad",
          "title": {
            "main": "Keyboards and Organs"
          },
          "libs": [
            {
              "title": {
                "main": "Keyboards and Organs"
              },
              "url": "https://rslivetech.github.io/StagePlot-Remake/drawio/Keyboards%20and%20Organs.xml"
            }
          ]
        },
        {
          "id": "stageplot.mic",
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
          "title": {
            "main": "Mic Stands"
          },
          "libs": [
            {
              "title": {
                "main": "Mic Stands"
              },
              "url": "https://rslivetech.github.io/StagePlot-Remake/drawio/Mic%20Stands.xml"
            }
          ]
        },
        {
          "id": "stageplot.monitor",
          "title": {
            "main": "Stage Monitors and IEM"
          },
          "libs": [
            {
              "title": {
                "main": "Stage Monitors and IEM"
              },
              "url": "https://rslivetech.github.io/StagePlot-Remake/drawio/Stage%20Monitors%20and%20IEM.xml"
            }
          ]
        },
        {
          "id": "stageplot.music_stand",
          "title": {
            "main": "Music Stands"
          },
          "libs": [
            {
              "title": {
                "main": "Music Stands"
              },
              "url": "https://rslivetech.github.io/StagePlot-Remake/drawio/Music%20Stands.xml"
            }
          ]
        },
        {
          "id": "stageplot.pedal",
          "title": {
            "main": "Effect Pedals"
          },
          "libs": [
            {
              "title": {
                "main": "Effect Pedals"
              },
              "url": "https://rslivetech.github.io/StagePlot-Remake/drawio/Effect%20Pedals.xml"
            }
          ]
        },
        {
          "id": "stageplot.percussion",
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
          "title": {
            "main": "Plucked Strings"
          },
          "libs": [
            {
              "title": {
                "main": "Plucked Strings"
              },
              "url": "https://rslivetech.github.io/StagePlot-Remake/drawio/Plucked%20Strings.xml"
            }
          ]
        },
        {
          "id": "stageplot.power",
          "title": {
            "main": "Power and Distro"
          },
          "libs": [
            {
              "title": {
                "main": "Power and Distro"
              },
              "url": "https://rslivetech.github.io/StagePlot-Remake/drawio/Power%20and%20Distro.xml"
            }
          ]
        },
        {
          "id": "stageplot.saxphone",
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
          "title": {
            "main": "Seats and Stools"
          },
          "libs": [
            {
              "title": {
                "main": "Seats and Stools"
              },
              "url": "https://rslivetech.github.io/StagePlot-Remake/drawio/Seats%20and%20Stools.xml"
            }
          ]
        },
        {
          "id": "stageplot.singer",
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
          "title": {
            "main": "PA Speakers"
          },
          "libs": [
            {
              "title": {
                "main": "PA Speakers"
              },
              "url": "https://rslivetech.github.io/StagePlot-Remake/drawio/PA%20Speakers.xml"
            }
          ]
        },
        {
          "id": "stageplot.string",
          "title": {
            "main": "Bowed Strings"
          },
          "libs": [
            {
              "title": {
                "main": "Bowed Strings"
              },
              "url": "https://rslivetech.github.io/StagePlot-Remake/drawio/Bowed%20Strings.xml"
            }
          ]
        },
        {
          "id": "stageplot.synth",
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
          "title": {
            "main": "Tables and Platforms"
          },
          "libs": [
            {
              "title": {
                "main": "Tables and Platforms"
              },
              "url": "https://rslivetech.github.io/StagePlot-Remake/drawio/Tables%20and%20Platforms.xml"
            }
          ]
        },
        {
          "id": "stageplot.wind",
          "title": {
            "main": "Wind Instruments"
          },
          "libs": [
            {
              "title": {
                "main": "Wind Instruments"
              },
              "url": "https://rslivetech.github.io/StagePlot-Remake/drawio/Wind%20Instruments.xml"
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
