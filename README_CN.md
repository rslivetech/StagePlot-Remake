[English](README.md) | **简体中文**

# StagePlot-Remake

> 致敬与纪念 StagePlotPro 开发者，延续经典舞台平面图视觉风格的高清重制与现代扩充素材库。  
> 本项目由 **[RS Live Technologies](https://rslive.tech/zh-Hans/open-source)** 制作并维护。

**[GitHub 仓库](https://github.com/rslivetech/StagePlot-Remake)** · **[RS Live 开源主页](https://rslive.tech/zh-Hans/open-source)** · **[在线预览图库](https://rslivetech.github.io/StagePlot-Remake/)** · **[最新 Releases](https://github.com/rslivetech/StagePlot-Remake/releases/latest)**

---

## 关于 RS Live Technologies

本开源素材库由 **[RS Live Technologies](https://rslive.tech/)** 制作并持续维护——*We make lives.*

- **GitHub 仓库**：[github.com/rslivetech/StagePlot-Remake](https://github.com/rslivetech/StagePlot-Remake)
- **RS Live 开源主页**：[rslive.tech/zh-Hans/open-source](https://rslive.tech/zh-Hans/open-source)

---

## 致敬与项目初衷

**StagePlotPro** 曾是现场扩声工程师、乐手与演出制作团队广泛使用的经典舞台平面图工具，以简洁高效、直观易读的器材图标风格陪伴了无数演出现场。

令人惋惜的是，据现场音频社区消息，StagePlotPro 的独立开发者 **Albert Francis** 疑已逝世（参见 [r/livesound 社区讨论](https://www.reddit.com/r/livesound/comments/1700war/is_stageplotpro_dead/)），原软件的购买与支持渠道也随之停摆，这一经典工具逐渐难以继续获取与维护。愿他安息。

本项目由 **[RS Live Technologies](https://rslive.tech/zh-Hans/open-source)** 发起制作，旨在纪念他对现场演出行业的贡献：

- **高清重制**：对经典 StagePlot 图标素材进行去重整理、透明通道精修与高清重制，忠实延续大家熟悉的视觉语言与构图比例。
- **持续扩充**：面向当代现场演出工作流，持续补充数字调音台、接口箱、网络音频、光纤/电源连接器、返听系统、个人混音、桌面合成器与效果器等现代器材素材。
- **社区传承**：让喜欢并习惯了经典 StagePlot 图片风格的音响工程师与行业社区，能够继续在 **draw.io (diagrams.net)** 及各类舞台图纸工具中使用熟悉、清晰、统一的素材。

---

## 素材总览与在线预览

当前仓库 `remake/` 目录仅收录审核通过的高清透明背景 PNG 成品素材：

- **29 个分类目录**
- **454 张高清透明 PNG 素材**（涵盖乐手、原声/电声乐器、打击乐、键盘与合成器、话筒与支架、返听与主扩音箱、数字调音台与效果器、接口与线缆连接器、全球常见电源与配电、舞台结构与机柜等）

### 在线素材图库（GitHub Pages）

本仓库内置了基于 **RS Live 设计系统** 构建的静态预览网页（`index.html`），托管于 **GitHub Pages**。你可以按分类筛选、关键词搜索全部 454 张素材，自由切换浅色纸面与暗场舞台预览底色（方便检查透明通道与细节），并一键下载单张高清 PNG 原图。

在仓库设置中开启方式：**Settings → Pages → Build and deployment → Source**，选择 **GitHub Actions**。

---

## 使用 Draw.IO 素材库

全部 **29 个分类图形库**（`512px` 轻量高清 WebP `<mxlibrary>` `.xml` 文件）及配置文件 `drawio-config.json` 会在每次推送到 `main` 时自动发布至 **GitHub Pages**；每次推送新标签（tag）也会同时打包离线 `.zip` 资源发布至 **Releases** 页面。

> **为什么使用分分类库？** draw.io 的单个 `.xml` 图形库文件只能平铺显示图标列表，不支持内部再建折叠文件夹。以下两种推荐方式都可以将 29 个分类作为独立的折叠分组完整加载到侧边栏。

### 方式一（推荐 · 网页版）：一键在 draw.io 中打开全部分类

点击下方链接即可直接打开 **app.diagrams.net**，无需下载文件，自动从 GitHub Pages 加载全部 **29 个可折叠分类面板**：

**[在 draw.io 中一键打开全部 29 个分类 →](https://app.diagrams.net/?clibs=Uhttps%3A%2F%2Frslivetech.github.io%2FStagePlot-Remake%2Fdrawio%2FAcoustic%2520Guitar.xml;Uhttps%3A%2F%2Frslivetech.github.io%2FStagePlot-Remake%2Fdrawio%2FArtists%2520and%2520Musicians.xml;Uhttps%3A%2F%2Frslivetech.github.io%2FStagePlot-Remake%2Fdrawio%2FBass%2520and%2520Amps.xml;Uhttps%3A%2F%2Frslivetech.github.io%2FStagePlot-Remake%2Fdrawio%2FChoir%2520and%2520Risers.xml;Uhttps%3A%2F%2Frslivetech.github.io%2FStagePlot-Remake%2Fdrawio%2FDevices%2520and%2520FX.xml;Uhttps%3A%2F%2Frslivetech.github.io%2FStagePlot-Remake%2Fdrawio%2FDJ%2520Gear.xml;Uhttps%3A%2F%2Frslivetech.github.io%2FStagePlot-Remake%2Fdrawio%2FDrums%2520and%2520Kits.xml;Uhttps%3A%2F%2Frslivetech.github.io%2FStagePlot-Remake%2Fdrawio%2FElectric%2520Guitar%2520and%2520Amps.xml;Uhttps%3A%2F%2Frslivetech.github.io%2FStagePlot-Remake%2Fdrawio%2FStage%2520Equipment%2520and%2520Racks.xml;Uhttps%3A%2F%2Frslivetech.github.io%2FStagePlot-Remake%2Fdrawio%2FGuitar%2520Stands.xml;Uhttps%3A%2F%2Frslivetech.github.io%2FStagePlot-Remake%2Fdrawio%2FIO%252C%2520Cables%2520and%2520Connectors.xml;Uhttps%3A%2F%2Frslivetech.github.io%2FStagePlot-Remake%2Fdrawio%2FKeyboards%2520and%2520Organs.xml;Uhttps%3A%2F%2Frslivetech.github.io%2FStagePlot-Remake%2Fdrawio%2FMicrophones.xml;Uhttps%3A%2F%2Frslivetech.github.io%2FStagePlot-Remake%2Fdrawio%2FMic%2520Stands.xml;Uhttps%3A%2F%2Frslivetech.github.io%2FStagePlot-Remake%2Fdrawio%2FStage%2520Monitors%2520and%2520IEM.xml;Uhttps%3A%2F%2Frslivetech.github.io%2FStagePlot-Remake%2Fdrawio%2FMusic%2520Stands.xml;Uhttps%3A%2F%2Frslivetech.github.io%2FStagePlot-Remake%2Fdrawio%2FEffect%2520Pedals.xml;Uhttps%3A%2F%2Frslivetech.github.io%2FStagePlot-Remake%2Fdrawio%2FPercussion.xml;Uhttps%3A%2F%2Frslivetech.github.io%2FStagePlot-Remake%2Fdrawio%2FPianos.xml;Uhttps%3A%2F%2Frslivetech.github.io%2FStagePlot-Remake%2Fdrawio%2FPlucked%2520Strings.xml;Uhttps%3A%2F%2Frslivetech.github.io%2FStagePlot-Remake%2Fdrawio%2FPower%2520and%2520Distro.xml;Uhttps%3A%2F%2Frslivetech.github.io%2FStagePlot-Remake%2Fdrawio%2FSaxophones.xml;Uhttps%3A%2F%2Frslivetech.github.io%2FStagePlot-Remake%2Fdrawio%2FSeats%2520and%2520Stools.xml;Uhttps%3A%2F%2Frslivetech.github.io%2FStagePlot-Remake%2Fdrawio%2FSingers.xml;Uhttps%3A%2F%2Frslivetech.github.io%2FStagePlot-Remake%2Fdrawio%2FPA%2520Speakers.xml;Uhttps%3A%2F%2Frslivetech.github.io%2FStagePlot-Remake%2Fdrawio%2FBowed%2520Strings.xml;Uhttps%3A%2F%2Frslivetech.github.io%2FStagePlot-Remake%2Fdrawio%2FSynthesizers.xml;Uhttps%3A%2F%2Frslivetech.github.io%2FStagePlot-Remake%2Fdrawio%2FTables%2520and%2520Platforms.xml;Uhttps%3A%2F%2Frslivetech.github.io%2FStagePlot-Remake%2Fdrawio%2FWind%2520Instruments.xml)**

*提示：你也可以在 **[在线预览图库](https://rslivetech.github.io/StagePlot-Remake/)** 中一键打开该链接，或直接复制桌面端配置 JSON。*

### 方式二（推荐 · 桌面端 / 长期同步）：配置同步

将全部 29 个分类永久添加到 draw.io 的 **更多图形 (More Shapes)** 菜单下的独立 **`StagePlot-Remake`** 分组中，并自动与 GitHub Pages 上最新发布的素材库保持同步（桌面版与网页版均适用）：

1. 打开 **draw.io**，进入 **其他 (Extras) → 配置 (Configuration...)**（或 **设置 (Settings) → 配置 (Configuration...)**）。
2. 复制并粘贴 **[`drawio-config.json`](https://rslivetech.github.io/StagePlot-Remake/drawio/drawio-config.json)** 的内容（或展开下方代码块直接复制）。*如果你已有其他自定义配置，请将 `"libraries"` 项合并到现有 JSON 中，避免覆盖原配置。*
3. 点击 **应用 (Apply)** 并重启/刷新 draw.io，然后点击左侧栏底部的 **+ 更多图形 (+ More Shapes...)**，在 **`StagePlot-Remake`** 分组下勾选所需分类即可。

<details>
<summary>展开查看可复制的 <code>drawio-config.json</code></summary>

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

### 离线素材包（备选）

1. 前往 **[Releases](https://github.com/rslivetech/StagePlot-Remake/releases/latest)** 页面下载最新压缩包：
   - `StagePlot-Remake-drawio-webp-<tag>.zip` — 512px 高清轻量 WebP 库（加载更快，含 29 个分类 `.xml` 与汇总库 `All-StagePlot-Remake.xml`）。
   - `StagePlot-Remake-drawio-png-<tag>.zip` — 384px 透明 PNG 库（适合 PDF/SVG 导出及旧版环境，兼容性最佳，含 29 个分类 `.xml` 与汇总库 `All-StagePlot-Remake.xml`）。
2. 解压后打开 **draw.io**，选择 **文件 (File) → 打开库 (Open Library from) → 设备 (Device...)**，可多选所需分类的 `.xml` 文件一次性导入。

> 提示：你也可以直接下载仓库中的 `remake/<分类名>/*.png` 透明 PNG 原图，用于 Keynote、Illustrator、Figma 及任意舞台平面图工具。

---

## 仓库结构

```text
.
├── remake/                              # 29 个分类的高清透明 PNG 素材成品（454 张）
├── index.html                           # 托管于 GitHub Pages 的静态素材预览网页
├── .github/
│   ├── scripts/
│   │   ├── build_drawio_libraries.py    # Draw.IO 图形库自动打包脚本
│   │   └── build_pages.py               # GitHub Pages 图库、缩略图与 draw.io 图形库/配置构建脚本
│   └── workflows/
│       ├── release-drawio.yml           # Tag 触发自动打包并发布 GitHub Release
│       └── deploy-pages.yml             # Push 触发自动构建并部署 GitHub Pages
├── LICENSE                              # MIT 开源协议
├── README.md                            # 英文 README（默认）
└── README_CN.md                         # 简体中文 README
```

---

## 自动化发布说明

推送新 tag 到 GitHub 后，CI 流水线会自动执行：

1. 将 `remake/` 下全部 29 个分类的高清素材打包为 draw.io 标准 `<mxlibrary>` 格式 `.xml` 图形库与汇总 `.zip` 包；
2. 自动读取该 tag 所指向提交的 **Commit 标题**作为 Release 名称，**Commit 正文**作为 Release 简介；
3. 自动创建或更新对应的 GitHub Release 并上传两个 `.zip` 产物。

```bash
git commit -m "v1.0.0: Initial HD remaster release" -m "454 approved stage plot assets across 29 categories."
git tag v1.0.0
git push origin main --tags
```

---

## 开源协议

本项目采用 **[MIT License](LICENSE)** 授权，**允许个人及商业用途使用、修改与分发**，仅需保留原始版权声明与许可声明。
