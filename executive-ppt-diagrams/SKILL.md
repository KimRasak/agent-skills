---
name: executive-ppt-diagrams
description: >-
  Generate PPT-ready executive flowcharts, architecture diagrams, and before/after
  comparison dashboards as editable vector SVG + 4K Retina PNG using Python SVG
  generation and Headless Chrome 2x rendering. Use when the user asks to create
  presentation diagrams, production flowcharts, metric comparison charts, or
  high-polish Chinese/English slide visuals that need sharp typography and clean
  white-background PPT aesthetics (instead of matplotlib, Mermaid, or image-gen).
---

# Executive PPT Diagrams (SVG + 4K Retina PNG)

Build crisp, white-background, slide-ready diagrams (flowcharts, multi-step pipelines, KPI before/after dashboards, architecture maps) by authoring pixel-accurate SVG in Python and rendering to 4K Retina PNG via Headless Chrome (`2×` scale).

## Why This Workflow

- **Avoids matplotlib / Mermaid limits**: Clean rounded cards, soft drop shadows (`feDropShadow`), multi-column grids, dashed feedback loops, and exact CJK typography.
- **Avoids AI image-gen flaws**: 100% accurate numbers, zero garbled Chinese characters, deterministic edits, and dual output (**4K PNG** for direct PPT paste + **vector SVG** for Figma/Illustrator).

## Workflow Steps

1. **Confirm Audience & Information Hierarchy**
   - Calibrate technical depth to the audience (executive slides emphasize outcomes, KPI deltas, and high-level stages rather than internal implementation jargon).
   - Structure every slide diagram into a **3-zone reading flow**:
     1. **Header (`y = 28–120`)**: Accent bar (`76×6px`), main title (`36px` bold), one-line subtitle (`18px`), plus top-right KPI pills or color legend.
     2. **Main Canvas (`y = 148–870`)**: Equal-width step cards with horizontal arrows + dashed feedback loops, **or** 4 hero before/after KPI cards + 2-column chart/evolution panels.
     3. **Bottom Takeaway Strip (`y = 890–1005`)**: Soft gradient summary bar highlighting 3–4 bottom-line metrics (cycle time, throughput, cost, scale).

2. **Author the SVG in Python**
   - Use pure white `#FFFFFF` background on a 16:9-friendly canvas (`1920×1040` or `1920×1020`, outer margin `44–48px`).
   - Use native CJK font stack:
     `'PingFang SC', 'Hiragino Sans GB', 'Noto Sans CJK SC', 'Microsoft YaHei', -apple-system, sans-serif`
   - Follow the color tokens, card geometry, and reusable patterns in [references/layout_patterns.md](./references/layout_patterns.md).
   - Keep only **one** focal highlight (e.g., core engine card or current best model bar) with stronger border (`2.0–2.2px`) and colored shadow; keep supporting elements calm (`1.2–1.5px` border, low-saturation tinted fills).
   - Compute text line breaks and bar widths explicitly from canvas pixel budgets so no label overflows its box.

3. **Render to 4K Retina PNG with the Helper Script**
   - Run [scripts/render_svg_to_png.py](./scripts/render_svg_to_png.py) (or import `render_svg_to_png` from it):
     ```bash
     python3 scripts/render_svg_to_png.py input.svg output.png --width 1920 --height 1040 --scale 2
     ```
   - The renderer automatically handles three common Headless Chrome pitfalls:
     - **Bare `&` XML errors**: regex-escapes unescaped `&` to `&amp;` and validates with `xml.etree.ElementTree.fromstring()`.
     - **Headless sandbox / Crashpad failure**: passes `--headless=new --disable-gpu --no-sandbox --user-data-dir=<fresh_tmp_dir>`.
     - **Bottom-wrap / window-chrome clipping**: renders with `--window-size={W},{H+160}` and crops exact `{W*scale}:{H*scale}:0:0` via `ffmpeg`.

4. **Visual QA (Mandatory)**
   - Inspect every rendered PNG visually before delivering:
     - Zero text clipping, overlap, or box overflow (especially CJK + English mixed strings and top-right legends).
     - Clean bottom edge (no ghost wrap or extra whitespace).
     - Clear visual hierarchy at slide scale.
   - Adjust coordinates/copy in Python, re-render, and re-inspect until spotless.

## Bonus: Video Overlays & Static Keyframe Strips

When generating captioned comparison videos or keyframe contact strips on systems where `ffmpeg` lacks `libfreetype` (`drawtext`), use the same SVG → Chrome PNG pipeline to render the white-framed header/footer template (`scale=1` for video frames, `scale=2` for static strips), then composite videos onto the frame with `ffmpeg -filter_complex "...overlay=x:y..."`.
