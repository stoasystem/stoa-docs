# 行星与星座素材（学生端视觉方案存档）

学生端重设计选定的视觉方案：扁平几何的太阳系行星、真实星座、降饱和的色板。
这里存的是可以直接复用的素材和数据，以及重新生成它们的脚本。

设计稿画布：https://claude.ai/artifact/NcZT1hucsnntB5Mzoan6y7
（设计说明、对照表、星座清单、备用行星、压力测试都在画布上）

状态：**只是设计存档，前端还没有接入。** 文件由脚本生成，没有在浏览器里逐个看过渲染效果。

## 目录

```
planet-system/
├── planets/                  11 个天体的 SVG：sun mercury venus earth moon mars jupiter saturn uranus neptune pluto
├── constellations/           88 个星座各一个 SVG（文件名是 IAU 三字母缩写），加 constellations.json
├── mapping.json              学科→行星、星团→天区、主题→星座、备用行星→预留星座
├── tokens.json / tokens.css  颜色、行星配色、阴影、圆角、线宽
└── scripts/
    ├── build.py              入口，重新生成上面全部文件
    ├── planets.py            扁平行星的画法和 token 的唯一来源
    ├── sky.py                读星表、投影、可见性、连线顺序、借星
    ├── mapping.py            学科、星团、主题、备用行星的对应表（人工维护）
    └── data/                 星表原始数据，来自 d3-celestial
```

## 重新生成

在 `stoa-docs/design/planet-system/` 下：

```bash
python3 scripts/build.py
```

只用 Python 标准库（3.9 以上即可），不联网。输出是确定的，重复运行结果逐字节相同。
要改颜色或行星画法，改 `scripts/planets.py`；要改主题对应哪个星座、备用行星预留什么，改 `scripts/mapping.py`；然后重新运行。
**不要手改生成出来的文件**，下次生成会被覆盖。

## 行星

- 统一 `viewBox="-72 -72 144 144"`，星球半径 40，圆心在原点；土星环、天王星环、太阳的光芒都在这个框内。
- 只用基本图形和纯色：没有渐变、滤镜、外部字体或图片。立体感来自一块硬边月牙阴影和一个偏移投影。
- 每个文件里的 clipPath id 是 `pc` 和 `pf`。**同一页内联多个行星 SVG 时 id 会重复**，要么用 `<img>` 引用，要么做成组件时给 id 加前缀（`planets.body(kind, uid)` 的第二个参数就是前缀）。

| 天体 | 状态 | 对应 |
| --- | --- | --- |
| sun | 在用 | 总进度 |
| earth | 在用 | 英语 |
| mars | 在用 | 德语 |
| jupiter | 在用 | 物理 |
| saturn | 在用 | 数学 |
| mercury | 备用 | 建议：信息学与编程 |
| venus | 备用 | 建议：法语（备选意大利语） |
| uranus | 备用 | 建议：化学（备选生物） |
| neptune | 备用 | 建议：地理 |
| pluto | 可选 | 建议：历史 |
| moon | 可选 | 建议：入门引导或复习，不是学科，不预留星座 |

备用和可选天体对应的学科是设计方的倾向，**没有经过产品确认**。理由和预留的星座在 `mapping.json` 的 `sparePlanets` 里。

## 星座

- 88 个星座全部来自星表，图形没有手编。每个星座单独做球极投影（投影中心是它连线星的平均方向），东在左、北在上，和肉眼看天一致。
- SVG 统一 `viewBox="0 0 200 160"`，连线星缩放到框内，四周留 16。只画连线和连线星，星点半径按星等算。
- SVG 的颜色通过 CSS 变量取：连线 `--stoa-star-line-solid`，星点 `--stoa-color-text`，线宽 `--stoa-stroke-constellation-unlit`。用 `<img>` 引用时取不到变量，会用写在文件里的默认值。
- `constellations.json` 每个星座有：`id`（缩写）、`la`（拉丁名）、`zh`（简体中文名）、`visibleAt47N`、`stars`（连线星，含 HIP 号、星等、中文星名、拜耳名、赤经赤纬、投影后的 x/y）、`lines`（每段连线是 `stars` 的下标序列）、`fieldStars`（界内可借的暗星，从亮到暗）。
- `stars` 的顺序就是知识点占用的顺序：从图形的一个端点出发，沿连线深度优先走一遍。
- 界内暗星的 x/y 可能落在 viewBox 之外，用的时候要自己重新算缩放（`sky.fit(c, w, h, pad, extra)`）。

## 映射规则

`mapping.json` 的主题用线上的 topicId 作键（例如 `zahlen`、`englisch-verben`）。

1. **学科→行星，星团→天区，主题→星座。** 四个学科、15 个星团、35 个主题，每个主题独占一个星座。
2. **容量。** 一个知识点占一颗星。先按 `stars` 的顺序占连线星；知识点比连线星少时，剩下的连线星只是图形，不是节点。
3. **借星。** 知识点比连线星多时，从 `fieldStars` 里按亮度从亮到暗取，这些是星座边界内 6 等以内的真实恒星。目前 5 个主题共借 25 颗，明细在每个主题的 `borrowedStars` 里。
4. **可见性。** 按北纬 47° 算：连线星的赤纬全部高于 −40° 记 `full`，部分高于记 `part`，全部低于记 `none`。已用的 35 个都是 `full`。注意 `full` 不等于好看到，天炉座最高只到地平线上十几度。
5. **贴切度。** `theme` 贴切（13 个），`weak` 勉强（6 个），`cap` 只是容量合适（16 个）。每个主题的 `reason` 写了理由。
6. **备用。** 没用到的 53 个星座里，`part` 或 `full` 的 30 个预留给五颗备用行星（`sparePlanets`），剩下 23 个全是 `none`，列在 `freeConstellations`。
7. **天区不是真实天区。** 它只是现有星团的新名字，同一天区里的星座在真实夜空并不相邻。

## Token

`tokens.css` 的变量名是 `--stoa-<组>-<名>`，行星是 `--stoa-planet-<天体>-<base|light|dark|band|spot>`。
接入前端时并进 `stoa-frontend/src/styles` 现有的 token，命名冲突以前端现有的为准。
对比度按色值算过（正文约 16:1，次级文字约 9:1，金色约 9:1，均对 `space` 底色），没有在屏幕上实测。

## 数据来源与许可

- `scripts/data/` 下的四个 JSON 原样取自 [d3-celestial](https://github.com/ofrohn/d3-celestial) 的 `data/` 目录：
  `stars.6.json`（6 等以内的恒星）、`starnames.json`（星名，含中文）、`constellations.json`、`constellations.lines.json`。
- d3-celestial 的许可证是 **BSD 3-Clause**，版权 © 2015 Olaf Frohn（2026-12-09 查看了仓库根目录的 LICENSE 文件）。
  许可证全文和版权声明放在 `scripts/data/LICENSE-d3-celestial.txt`，再分发时要一起带上。
- d3-celestial 自己的数据又来自哪些星表、那些星表各是什么许可：**未核实**。
- 88 个星座的简体中文名是 `scripts/sky.py` 里手写的通用译名。中文星名取自 `starnames.json`，原文有繁体字，脚本只改了碰到的四个字（搖、萁、鈎、構），**没有做完整的繁简转换**，用到新的星座时要再看一眼。
- 行星、星座的文字说明（`reason`、`facts`）是设计时写的常识性描述，没有逐条请天文方面的人审过。
