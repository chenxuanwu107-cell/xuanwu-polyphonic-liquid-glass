# Compositor Zero-Jank Performance, Pelagic Physical-to-Paper Ocean & Operate-Mode UX Microcopy Specification

Cleanroom engineering synthesis combining Chen Xuanwu's 45-page spatial portfolio & 8 real ocean reference captures with permissive (`Apache-2.0` / `MIT` / `BSD-3-Clause`) graphics, compositor, and UX writing standards.

## 1. Zero-Jank Compositor & WebGL Lifecycle Laws

1. **Zero Forced Synchronous Reflow Inside RAF**: Never call `getBoundingClientRect()` or `getComputedStyle()` inside a per-frame `requestAnimationFrame` callback. Cache element bounds via `ResizeObserver` and pointer/theme dirty flags.
2. **Blur Stacking Budget & Modal Occlusion Gate**:
   - Follow the Apple HIG Two-Layer Law: `.xw-glass-chrome` (`saturate(180%) blur(20px..28px)`) ONLY on floating navigation/dock chrome, never on `.xw-content-card`.
   - Cap active simultaneous `backdrop-filter` layers in viewport to `<= 2` (`<= 1` during `360 ms` FLIP morph transitions `body[data-xw-morphing="1"]`). When a full modal overlay opens, suspend `backdrop-filter` on occluded background stage pills.
   - Exclude Windows `WebView2` (`Edg/`) from SVG `feDisplacementMap` rim refraction (`!/Edg\/|OPR\/|Firefox\//.test(ua)`), falling back cleanly to hardware-accelerated CSS frost.
3. **Idle `0 fps / 0% GPU` Sleep & Visibility Teardown**:
   - Pair every `requestAnimationFrame` loop with `cancelAnimationFrame` and a `document.addEventListener('visibilitychange', ...)` pause gate.
   - Gate every infinite CSS `@keyframes` with `animation-play-state: paused` when hidden and `@media (prefers-reduced-motion: reduce)`.
   - On intro skip (`Space / Esc`) or completion, immediately detach temporary boot WebGL canvases and release GPU resources via `WEBGL_lose_context.loseContext()` and `.dispose()`.
4. **Hysteresis Adaptive Retina DPR Governor**:
   - Clamp desktop GPU DPR to `[1.5, 2.0]` at locked `60 fps`.
   - Step down to `1.25` **only** if `frameDeltaMs > 15.8` for `8` consecutive frames; step back up only after `60` consecutive frames `< 13.5 ms` (zero per-frame oscillation).

## 2. Pelagic 3-Zone Physical-to-Paper Water Math (Branchless GLSL, `else if == 0`)

- **Zone A (Pure Physical Ocean, `0.00s..2.00s`, `fantasyMask == 0.0`)**:
  - 8 deep-water Gerstner modes (`sum(Q) <= 0.95`) with CPU `float64` phase wrapping `[0, 2*PI)` to eliminate `omega*t` floating-point drift.
  - Per-wave pixel-footprint anti-aliasing fade: `fade = 1.0 - smoothstep(0.18 * L, 0.50 * L, footprint * 2.0)` combined with `exp(-dist * 0.0085)` near-field capillary retention.
  - Dual counter-advected capillary micro-normal octaves blended into analytic `normalize(cross(dPdz, dPdx))`.
  - Dielectric water Schlick Fresnel (`F0 = 0.02`, power `5.0`) + horizon reflection clamp `R.y = abs(R.y) + 0.002` (eliminating grey smears on steep wave backs).
  - Dual-lobe sun-path diamond glints (`roughCore = 0.028`, `roughSheen = 0.11`) + Jacobian crest foam `J = dPdx.x*dPdz.z - dPdx.z*dPdz.x` + Beer-Lambert subsurface emerald transmittance `exp(-depth * sigmaRgb)`.
- **Zone B (`19.47°` Kelvin Wake -> 6-Layer Translucent Glass Water)**:
  - Transitions behind the boat's `19.47°` Kelvin wake wavefront into `#0B1F56 -> #1274BD -> #8CEEFF` translucent crystal water, dual-prism caustics, `smoothstep(0.73, 0.79, NdotH)` ribbon highlights, 4-point star glints, and `#ECFDFF` rim lines.
- **Zone C (8-Reef Huygens Diffraction -> Colorless Cold-Press Paper Ripples)**:
  - Drains 100% blue water pigment across `[-2.6m, 0.0m]` shoreline depth directly onto cold-pressed paper (`#F4EFE6` Day / `#0E1117` Night), leaving crisp `fwidth`-anti-aliased concentric Huygens ripples.

## 3. Operate-Mode UX Microcopy & Progressive Diagnostic Disclosure

1. **Zero Skeleton Mutation**: All UI copy lives in a single frozen dictionary (`Object.freeze({ common, solo, diagnosticMeta })`). Replacement Chinese copy must stay `<=` original CJK display width so capsule pills and rosette buttons never wrap or shift bounding boxes.
2. **Verb-Object Clarity Over Control-Panel Costume**:
   - Primary buttons and modal headers state *what happens on click* in calm, direct everyday Chinese (`检测连接状态`, `同步最新内容`, `工具与技能体检`, `异常记录与排障`).
   - Never expose raw ports (`:8000`, `:1234`), SQLite pragmas (`mode=ro&immutable=1`), filenames (`onboarding_completed.json`, `SKILL.md`), developer stubs (`测试预留函数`, `增量注水`, `一键热更覆盖`), or internal ALL_CAPS enums on primary buttons or modal titles.
   - Demote technical identifiers into collapsed `<details class="xw-tech-meta">` drawers styled in `ui-monospace` (`11px`).
3. **Typography & Cleanroom Tone**:
   - `0` stiff `U+60A8` (`您`), `0` Emoji/Dingbats in UI controls, typographic `…` (`U+2026`) instead of ASCII `...`, `font-variant-numeric: tabular-nums` on numbers, and `+0.01em` tracking lift for light-on-dark Night mode.
