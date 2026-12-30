# Xuanwu Polyphonic Liquid Glass (`xuanwu-polyphonic-liquid-glass`)

**A source-available frontend design skill for AI agents, with Liquid Glass interfaces, Pelagic WebGL2 water guidance, Chinese UX microcopy, Feishu Card 2.0 projection, and deterministic visual and performance audits.**

Created by **Chen Xuanwu (陈宣伍)** · **Anti-entropy Creative Studio (逆熵创意工作室)**

## Why This Skill Exists

Most AI coding agents generate frontends with four recurring defects:
1. **AI Plastic Slop**: Frosted glass slapped onto every data card until text loses contrast, `1px solid` grey box cages everywhere, rainbow button bars, and decorative eyebrow labels.
2. **Hidden Compositor & Retina Jank**: Synchronous `getBoundingClientRect()` / `getComputedStyle()` calls inside `requestAnimationFrame`, 5 stacked `backdrop-filter` layers burning Retina memory bandwidth, unpaused background animations, and Windows `WebView2` (`Edg/`) SVG `feDisplacementMap` software-rendering stalls.
3. **Synthetic CG Water**: Horizon moiré boiling, pale grey smears on wave backs, and flat turquoise paint instead of physical subsurface scattering and paper-ground transitions.
4. **Control-Panel Costume Jargon**: Primary buttons and modal headers leaking raw ports (`:8000`), SQLite pragmas (`mode=ro&immutable=1`), filenames (`.json`), and internal developer stubs (`测试预留函数`, `增量注水`).

**Xuanwu Polyphonic Liquid Glass** solves all four by combining **10 non-negotiable spatial & optical laws** (distilled from 45 pages of physical paper/wire sculpture, J.S. Bach *BWV 846* 4-voice polyphony audience experiments, and empirical visual-centroid math) with **two zero-dependency Python verification scripts** that reject non-compliant code and unbalanced UI screenshots automatically.

## What's Inside

| Path | Role |
| :--- | :--- |
| `SKILL.md` | Master agent instructions compatible with Claude Code, Codex, Gemini CLI, Cursor, and Windsurf |
| `scripts/audit_visual_balance_and_hig.py` | **Deterministic Aesthetic, UX Microcopy & Pixel-Centroid Auditor**: enforces Apple HIG Two-Layer Glass, color rationing (`<= 1` primary CTA/bar), zero leaked backend jargon on primary UI, Feishu Card Schema 2.0 hygiene, and **1st–99th percentile geometric centre vs visual weight centroid balance** (`32%–78%` breathing negative space) directly on PNG screenshots |
| `scripts/audit_frontend_perf_and_webgl.py` | **Deterministic 60fps Performance & WebGL Lifecycle Auditor**: enforces `backdrop-filter` & `filter: blur()` budgets, Retina DPR clamping, RAF/timer/`visibilitychange`/`loseContext` parity, Windows WebView2 SVG refraction guard, optional hero-file SHA-256 byte locks, and branchless cleanroom rules |
| `scripts/compile_headless_projection.py` | **Headless Dual-Surface Compiler**: compiles one `PolyphonicWorkspaceSurface` JSON state tree simultaneously into an Apple Liquid Glass HTML view (`CSP: script-src 'none'` safe) and a Feishu Interactive Card `schema: "2.0"` JSON |
| `assets/xuanwu-polyphonic-glass.css` | Pure-CSS Apple Liquid Glass stylesheet (frosted chrome, upper-left `1px` uneven bevel rim, Ruth Asawa displaced dual-layer structural shadows, `@supports` & `prefers-reduced-transparency` fallbacks) |
| `assets/refraction_progressive.js` | Zero-dependency sRGB rim-refraction enhancer strictly gated to pure Chromium (automatically bypassing Safari blank-panel bugs and Windows `WebView2` `Edg/` software stalls) |
| `assets/xw_ui_copy_ledger.js` | Frozen declarative `Object.freeze` human-centric Chinese microcopy ledger decoupling UI text from DOM geometry and demoting diagnostic tokens into secondary `<details>` drawers |
| `references/` | Full architectural & mathematical specs: 45-page ECD sculpture/polyphony visual judgment ledger, Pelagic 3-zone physical-to-paper water shader math, and Headless-to-Feishu v2.0 mapping contract |
| `examples/sample_polyphonic_surface.json` | Ready-to-run headless polyphonic workspace example |

## Quick Start

### 1. Clone & Install as an AI Agent Skill

Clone the default branch and copy the skill into your project or global skills directory:

```bash
git clone https://github.com/chenxuanwu107-cell/xuanwu-polyphonic-liquid-glass.git

# Claude Code
cp -R xuanwu-polyphonic-liquid-glass .claude/skills/

# Codex / Gemini / Cursor / Universal Agent Skills
cp -R xuanwu-polyphonic-liquid-glass .agents/skills/
```

### 2. Compile a Headless Multi-Voice View to Liquid Glass HTML + Feishu Card v2.0

```bash
python3 scripts/compile_headless_projection.py \
  --input examples/sample_polyphonic_surface.json \
  --out-html /tmp/demo_liquid_glass.html \
  --out-feishu /tmp/demo_feishu_v2.json
```

### 3. Run the Deterministic Aesthetic, Microcopy & Performance Auditors

```bash
python3 scripts/audit_visual_balance_and_hig.py \
  --css assets/xuanwu-polyphonic-glass.css \
  --html /tmp/demo_liquid_glass.html \
  --feishu-card /tmp/demo_feishu_v2.json

python3 scripts/audit_frontend_perf_and_webgl.py \
  --targets assets/xuanwu-polyphonic-glass.css assets/xw_ui_copy_ledger.js \
  --refraction-js assets/refraction_progressive.js
```

To audit a rendered UI screenshot (`1440x900` or `2880x1800` PNG) for active negative-space ratio and 1st–99th percentile implied centre balance (requires `Pillow` and `numpy`):

```bash
python3 scripts/audit_visual_balance_and_hig.py --image rendered_screenshot.png
```

## License

The covered project material is available under the [**XCSOA Individual & Independent Professional Use License v0.1.0**](LICENSE), the same custom source-available terms used by XCSOA R01–R03. The license permits eligible individual and independent professional use, including paid client work within its terms. Organizational operation requires a separate written license.

Prior Apache-2.0 grants for the previously published `v2.0.0` remain in effect. See [NOTICE](NOTICE) for adoption and [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md) for upstream attribution.
