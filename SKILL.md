---
name: xuanwu-polyphonic-liquid-glass
description: Design, optimize, compile, and audit polyphonic UIs across Apple Liquid Glass web/desktop surfaces (macOS/iOS 26-27 HIG), Pelagic WebGL2 realistic-to-paper water stages, Operate-mode human-centric Chinese UX microcopy, and Feishu Interactive Card Schema 2.0. Distilled from Chen Xuanwu's 45-page spatial sculpture & Bach polyphony portfolio plus cleanroom WebGL ocean, 60fps compositor performance, 8-state interactive QA, and UX writing standards.
license: XCSOA Individual & Independent Professional Use License v0.1.0 (see LICENSE)
---
# Xuanwu Polyphonic Liquid Glass, Zero-Jank WebGL Ocean & Human-Centric UX Skill

Compile and govern multi-voice cognitive interfaces across Apple Liquid Glass web/desktop surfaces, 60fps Pelagic WebGL2 stages, and Feishu Card Schema 2.0, backed by deterministic spatial centroid, compositor performance, and microcopy cleanroom auditors.

## When to Use

- Designing or refactoring web dashboards, Tauri v2 + Vue 3 desktop apps (`.dmg` / `.exe`), or interactive portals using Apple Liquid Glass aesthetics without sacrificing readability or `CSP: script-src 'none'` safety.
- Auditing and optimizing frontend rendering performance: Retina DPR hysteresis scaling, `backdrop-filter` blur budgets, synchronous-reflow elimination inside `requestAnimationFrame`, WebGL teardown, and idle `0 fps / 0% GPU` sleep.
- Authoring or tuning physical-to-stylized WebGL2 ocean shaders (Zone A realistic Gerstner + capillary micro-normal + horizon-clamped Schlick Fresnel + Jacobian crest foam; Zone B `19.47°` Kelvin wake + translucent glass caustics; Zone C Huygens colorless cold-press paper ripples).
- Rewriting button, capsule, onboarding, and modal microcopy in `Operate` mode—eliminating leaked backend jargon while preserving 100% of DOM skeleton geometry.
- Compiling headless `PolyphonicWorkspaceSurface` state into Liquid Glass HTML + Feishu Card Schema 2.0 JSON (`scripts/compile_headless_projection.py`).

## Ten Core Spatial, Optical & Performance Invariants

1. **Separate Skeleton from Surface & Copy (`Object.freeze` Ledgers)**: Keep data hierarchy in headless JSON (`PolyphonicWorkspaceSurface`) and all user-facing strings in a frozen declarative copy ledger (`assets/xw_ui_copy_ledger.js`). Never tangle copy edits with layout geometry or business logic.
2. **Glass on Functional Chrome Only, Never on Content Cards (HIG Two-Layer Law)**: Float topbars, control docks, capsule switchers, and popovers in `.xw-glass-chrome` (`saturate(180%) blur(20px..28px)` + uneven `1px` upper-left bevel rim). Keep data cards, tables, and forms strictly opaque (`.xw-content-card` `#FFFFFF` day / `#1B1C22` night). Cap active overlapping `backdrop-filter` layers to `<= 2` (`<= 1` during `360 ms` FLIP morphs).
3. **Expose Parallel Polyphonic Voices Without Flattening (Bach BWV 846 Rule)**: Present primary cognitive voices in co-visible `.xw-voice-lanes` on desktop, and fold secondary evidence or diagnostic trails into `collapsible_panel` / `<details class="xw-tech-meta">` drawers.
4. **Guide Focus via Density Gradients & Active Negative Space (Aycock Limit Curve)**: Keep `32%–78%` of the viewport as open breathing ground (`#F4EFE6` cold-pressed paper day / `#0E1117` night), verified by 1st–99th percentile geometric centre vs visual weight centroid (`offset <= 0.28`).
5. **Cluster Micro-Units into Local Groups (`Unit -> LocalGroup -> Whole`)**: Anchor groups with Ruth Asawa's displaced dual-layer structural shadow (`4px 12px 28px -6px`) and `0.5px` low-alpha hairlines instead of `1px solid` box cages.
6. **Ration Color Strictly**: Allow **at most one** primary accent CTA (`.xw-btn-primary` / Feishu `primary_filled`) per action bar; reserve `#FF3B30` strictly for irreversible destructive actions.
7. **Zero-Jank Compositor & Idle `0 fps` Discipline**:
   - Animate `transform` and `opacity` only (`0` `transition: all`, `0` per-frame `getBoundingClientRect()` / `getComputedStyle()`, `0` per-frame `:root` `style.setProperty`).
   - Pair every `requestAnimationFrame` / `setInterval` with cancellation + `visibilitychange` pause; release temporary WebGL stages via `WEBGL_lose_context.loseContext()` immediately after intro skip or completion; enter `0 fps` demand-render sleep when idle.
   - Hysteresis Retina DPR governor: `[1.5, 2.0]` on desktop GPUs at `60 fps`, stepping down to `1.25` only after `8` consecutive frames `> 15.8 ms`.
8. **Pelagic 3-Zone Physical-to-Paper Water Continuity**:
   - Zone A (Physical Ocean): 8-mode Gerstner (`sum(Q) <= 0.95`), CPU `float64` `[0, 2*PI)` phase wrap, pixel-footprint wave fade `1.0 - smoothstep(0.18*L, 0.50*L, foot*2.0)`, Schlick Fresnel (`F0 = 0.02`) with horizon clamp `R.y = abs(R.y) + 0.002`, dual-lobe sun diamond sparkle (`roughCore = 0.028`, `roughSheen = 0.11`), Jacobian crest foam, and Beer-Lambert emerald transmittance.
   - Zone B (Stylized Glass Water): `19.47°` Kelvin wake -> 6-layer translucent glass water & dual-prism caustics.
   - Zone C (Shoreline Paper Handoff): Huygens reef diffraction draining 100% water pigment onto `#F4EFE6` / `#0E1117` cold-press paper ripples.
9. **Operate-Mode Human-Centric Microcopy & Progressive Disclosure**:
   - Primary buttons (`[Verb][Object]`) and modal titles use calm, clear everyday phrasing within existing CJK width budgets (`0px` bounding-box wrap/shift).
   - `0` stiff honorifics (`U+60A8`), `0` Emoji/Dingbats in UI controls, typographic `…` (`U+2026`), `tabular-nums` for numbers, and `0` leaked ports/filenames/SQLite pragmas/ALL_CAPS enums on primary chrome (demote to collapsed `<details class="xw-tech-meta">` monospace drawers).
10. **Table-Driven Cleanroom Maintainability**:
    - Favor declarative frozen lookup tables (`Object.freeze` / `MappingProxyType`) over `else if` / `elif` chains (`0` `else if`, `0` `elif`, `<= 4` AST branches per function, `0` runtime `createElement('style')`, `0` external CDN dependencies).

## Deterministic Verification Workflow

Consult `references/ecd-45p-visual-judgment-ledger.md`, `references/pelagic-water-perf-and-microcopy-spec.md`, and `references/feishu-v2-headless-mapping-spec.md` for full equations and mapping tables.

### 1. Audit Performance, WebGL Lifecycle & WebView2 Guard

```bash
python3 scripts/audit_frontend_perf_and_webgl.py \
  --targets dist/index.html \
  --refraction-js assets/refraction_progressive.js
```

### 2. Audit HIG Two-Layer Glass, UX Microcopy Cleanroom & Spatial Centroid

```bash
python3 scripts/audit_visual_balance_and_hig.py \
  --html dist/index.html \
  --image rendered_stage.png
```

## Gotchas

- **Safari & Windows WebView2 (`Edg/`) SVG `backdrop-filter` traps**: Safari paints blank panels on `backdrop-filter: url(#id)`, and Windows WebView2 (`Edg/`) stalls in software compositing on `feDisplacementMap`. `assets/refraction_progressive.js` strictly restricts SVG rim displacement to pure non-Edge Chromium (`!/Edg\/|OPR\/|Firefox\//.test(ua)`).
- **Children inside glass chrome**: Never set an opaque `background` or inner `border` on child items inside `.xw-topbar` or `.xw-sidebar`.
- **Typography floors**: Never use `font-weight < 400` or `font-size < 11px`; apply `+0.01em` tracking and slight line-height lift for light-on-dark Night mode (`#0E1117`).
