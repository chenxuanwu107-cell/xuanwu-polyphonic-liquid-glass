# Headless Polyphonic UI to Feishu Card Schema 2.0 & Liquid Glass Web Mapping Contract

## 1. Architecture Overview (One Headless Skeleton, Two Honest Surfaces)

Following ECD Case C03 (`Surface != Supporting Framework`):

- **Skeleton (`PolyphonicWorkspaceSurface` JSON / Python Dataclass / TypeScript Interface)**:
  Holds pure semantic hierarchy (`Unit -> LocalCapsuleGroup -> PolyphonicVoiceSection -> Surface`), data bindings (`actor_id`, `parent_task_lineage_id`, `session_id`, `observation_refs`), and typed `HeadlessActionSpec` intents. Zero CSS classes or Feishu tag names leak into the skeleton.
- **Surface A (`LiquidGlassWebAdapter`)**:
  Projects the skeleton into Apple Liquid Glass HTML/CSS (`xuanwu-polyphonic-glass.css`). Topbar and navigation float in `.xw-glass-chrome`; content voices sit on opaque `.xw-content-card` surfaces over `.xw-ambient-ground`. Works with **zero JS** (`CSP: script-src 'none'`) for hardened local admin views, or with `refraction_progressive.js` / Vue 3 in Tauri `.dmg` / `.exe`.
- **Surface B (`FeishuCardV2Adapter`)**:
  Projects the exact same skeleton into Feishu Interactive Card `schema: "2.0"` JSON (`header` + `body.elements`), and normalizes inbound `card.action.trigger` callbacks into `HeadlessActionIntent`.

## 2. Exact Structural Element Mapping Table

| Headless IR Node | Apple Liquid Glass Web / Tauri Surface | Feishu Card `schema: "2.0"` Surface |
| :--- | :--- | :--- |
| `SurfaceChromeBar` | `<header class="xw-topbar xw-glass-chrome">` with `.xw-capsule-track` tabs | `header` (`template`: `wathet` neutral or `red` only on destructive alert, sentence-case title + subtitle) |
| `PolyphonicVoiceSection` | `<section class="xw-content-card">` inside `.xw-voice-lanes` parallel grid | Primary voice inline; secondary voices (`CTX*`, `E*`, 14d trajectories) wrapped in `collapsible_panel` (`expanded: false`) |
| `MetricCapsuleGroup` | `.xw-metric-cluster` -> `.xw-metric-unit` nested tiles (zero outer borders) | `column_set` (`flex_mode: "bisect"` or `"trisect"`, `background_style: "grey"` subtle capsule) |
| `HairlineRecordList` | `<ul class="xw-inset-list">` with `0.5px` low-alpha `--xw-hairline` | Compact markdown lines with subtle grey sub-captions (`<font color='grey'>`), zero noisy horizontal-rule spam |
| `ActionCapsuleBar` | `<form method="POST">` or button bar: **max 1** `.xw-btn-primary` or `.xw-btn-destructive` | `column_set` action row or `form` container: **max 1** `primary_filled` / `danger_filled` button; others `default` |
| `FeedbackInputSlot` | `<input class="xw-input">` inside native `<form>` with CSRF nonce | Feishu v2.0 `input` component inside `form` container so typed `feedback_supplement` submits atomically with button click |

## 3. Callback & Security Invariants

1. **No Raw Internal Enum Exposure**: Internal intent codes (`CONTINUE_SAME_WORK`, `HANDOFF_NEW_STAGE`, `ARCHIVE_WORKSPACE`, `REBIND_PROFILE_KEY`) stay inside `action.value.intent_code`; visible labels are always natural human language.
2. **Bidirectional Round-Trip**: Both local `POST` form submissions and Feishu `card.action.trigger` JSON frames decode to `HeadlessActionIntent(intent_code, channel, actor_external_id, target_id, form_values, raw_meta)`.
