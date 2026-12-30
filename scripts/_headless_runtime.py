# SPDX-License-Identifier: LicenseRef-XCSOA-Individual-Independent-Professional-Use-0.1.0
"""Headless Polyphonic UI Intermediate Representation (Skeleton separated from Surface).

Distilled from Chen Xuanwu's 45-page portfolio (Bach 4-voice polyphony, Shlian/Aycock skeleton-surface
separation & density gradients, Ruth Asawa Unit -> LocalGroup -> Whole hierarchy) for dual projection
into Apple Liquid Glass Web/Tauri and Feishu Interactive Card Schema 2.0.
"""
from __future__ import annotations

from dataclasses import asdict, dataclass, field
from typing import Any


@dataclass(frozen=True)
class MetricUnit:
    label: str
    value: str
    sublabel: str = ""


@dataclass(frozen=True)
class RecordUnit:
    title: str
    meta: str = ""
    badge: str = ""


@dataclass(frozen=True)
class InputSlotSpec:
    name: str
    placeholder: str
    input_type: str = "text"
    required: bool = False


@dataclass(frozen=True)
class HeadlessActionSpec:
    intent_code: str
    label_zh: str
    role: str = "neutral"  # 'neutral' | 'primary' | 'destructive'
    target_id: str = ""
    extra_payload: dict[str, Any] = field(default_factory=dict)


@dataclass(frozen=True)
class PolyphonicVoiceSection:
    voice_id: str
    title_zh: str
    voice_tag: str
    priority: str = "primary"  # 'primary' (expanded) | 'secondary' (collapsible in Feishu)
    metrics: tuple[MetricUnit, ...] = ()
    records: tuple[RecordUnit, ...] = ()
    inputs: tuple[InputSlotSpec, ...] = ()
    actions: tuple[HeadlessActionSpec, ...] = ()
    form_endpoint: str = ""
    fold_detail_title: str = ""
    fold_detail_lines: tuple[str, ...] = ()


@dataclass(frozen=True)
class PolyphonicWorkspaceSurface:
    surface_id: str
    brand_title: str
    brand_subtitle: str
    hero_heading: str
    hero_summary: str
    active_route: str
    nav_items: tuple[tuple[str, str], ...]
    voices: tuple[PolyphonicVoiceSection, ...]
    csrf_nonce: str = ""

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)


@dataclass(frozen=True)
class HeadlessActionIntent:
    intent_code: str
    channel: str  # 'WEB_DASHBOARD' | 'FEISHU_CARD_V2'
    actor_external_id: str
    target_id: str
    form_values: dict[str, str]
    raw_meta: dict[str, Any] = field(default_factory=dict)


def surface_from_dict(raw: dict[str, Any]) -> PolyphonicWorkspaceSurface:
    voices = tuple(
        PolyphonicVoiceSection(
            voice_id=v["voice_id"],
            title_zh=v["title_zh"],
            voice_tag=v.get("voice_tag", ""),
            priority=v.get("priority", "primary"),
            metrics=tuple(MetricUnit(**m) for m in v.get("metrics", ())),
            records=tuple(RecordUnit(**r) for r in v.get("records", ())),
            inputs=tuple(InputSlotSpec(**i) for i in v.get("inputs", ())),
            actions=tuple(HeadlessActionSpec(**a) for a in v.get("actions", ())),
            form_endpoint=v.get("form_endpoint", ""),
            fold_detail_title=v.get("fold_detail_title", ""),
            fold_detail_lines=tuple(v.get("fold_detail_lines", ())),
        )
        for v in raw.get("voices", ())
    )
    return PolyphonicWorkspaceSurface(
        surface_id=raw["surface_id"],
        brand_title=raw["brand_title"],
        brand_subtitle=raw.get("brand_subtitle", ""),
        hero_heading=raw["hero_heading"],
        hero_summary=raw.get("hero_summary", ""),
        active_route=raw.get("active_route", "overview"),
        nav_items=tuple((pair[0], pair[1]) for pair in raw.get("nav_items", ())),
        voices=voices,
        csrf_nonce=raw.get("csrf_nonce", ""),
    )


"""Apple Liquid Glass Web / Local Dashboard Projection Adapter (CSP script-src 'none' compatible)."""


from html import escape
# inline headless_ir
# (


_BTN_CLASS = {
    "primary": "xw-btn xw-btn-primary",
    "destructive": "xw-btn xw-btn-destructive",
    "neutral": "xw-btn",
}


def _esc(val: object) -> str:
    return escape(str(val or ""), quote=True)


def _enforce_single_primary_role(actions: tuple[HeadlessActionSpec, ...]) -> list[tuple[HeadlessActionSpec, str]]:
    out: list[tuple[HeadlessActionSpec, str]] = []
    seen_primary = False
    for act in actions:
        role = act.role
        if role == "primary" and seen_primary:
            role = "neutral"
        if role == "primary":
            seen_primary = True
        out.append((act, _BTN_CLASS.get(role, "xw-btn")))
    return out


def _render_voice_card(voice: PolyphonicVoiceSection, csrf_nonce: str) -> str:
    parts = [
        '<section class="xw-content-card" data-voice-id="' + _esc(voice.voice_id) + '">',
        '<div class="xw-voice-header"><h2>' + _esc(voice.title_zh) + '</h2>'
        '<span class="xw-voice-tag">' + _esc(voice.voice_tag) + '</span></div>',
    ]
    if voice.metrics:
        tiles = "".join(
            '<div class="xw-metric-unit"><span>' + _esc(m.label) + "</span><strong>" + _esc(m.value) + "</strong>"
            + ('<div class="xw-sub">' + _esc(m.sublabel) + "</div>" if m.sublabel else "") + "</div>"
            for m in voice.metrics
        )
        parts.append('<div class="xw-metric-cluster">' + tiles + "</div>")
    if voice.records:
        items = "".join(
            "<li><div><strong>" + _esc(r.title) + "</strong>"
            + ('<div class="xw-sub">' + _esc(r.meta) + "</div>" if r.meta else "")
            + "</div>" + ('<span class="xw-sub">' + _esc(r.badge) + "</span>" if r.badge else "") + "</li>"
            for r in voice.records
        )
        parts.append('<ul class="xw-inset-list">' + items + "</ul>")
    parts.append(_render_inputs_and_actions(voice, csrf_nonce))
    if voice.fold_detail_lines:
        lines = "<br>".join(_esc(line) for line in voice.fold_detail_lines)
        parts.append(
            '<details class="xw-fold"><summary>' + _esc(voice.fold_detail_title or "展开结构轨迹明细")
            + '</summary><div class="xw-sub" style="margin-top:8px">' + lines + "</div></details>"
        )
    parts.append("</section>")
    return "".join(parts)


def _render_inputs_and_actions(voice: PolyphonicVoiceSection, csrf_nonce: str) -> str:
    if not voice.inputs and not voice.actions:
        return ""
    inputs_html = "".join(
        '<input class="xw-input" name="' + _esc(inp.name) + '" type="' + _esc(inp.input_type)
        + '" placeholder="' + _esc(inp.placeholder) + '"' + (" required" if inp.required else "") + ">"
        for inp in voice.inputs
    )
    styled_actions = _enforce_single_primary_role(voice.actions)
    btns_html = "".join(
        '<button type="submit" name="intent_code" value="' + _esc(act.intent_code)
        + '" class="' + cls + '">' + _esc(act.label_zh) + "</button>"
        for act, cls in styled_actions
    )
    hidden = '<input type="hidden" name="csrf_nonce" value="' + _esc(csrf_nonce) + '">'
    target_val = voice.actions[0].target_id if voice.actions else ""
    hidden_target = '<input type="hidden" name="target_id" value="' + _esc(target_val) + '">'
    bar = '<div class="xw-action-bar">' + inputs_html + btns_html + "</div>"
    if voice.form_endpoint:
        return '<form method="POST" action="' + _esc(voice.form_endpoint) + '">' + hidden + hidden_target + bar + "</form>"
    return bar


def render_liquid_glass_page(
    surface: PolyphonicWorkspaceSurface,
    css_text: str,
    *,
    include_optional_refraction_js: bool = False,
    refraction_js_src: str = "/refraction_progressive.js",
) -> str:
    tabs = "".join(
        '<a class="xw-capsule-tab xw-chrome-item" href="/' + _esc(route) + '"'
        + (' aria-current="page"' if route == surface.active_route else "") + ">" + _esc(label) + "</a>"
        for route, label in surface.nav_items[:4]
    )
    side_links = "".join(
        '<a class="xw-nav-link xw-chrome-item" href="/' + _esc(route) + '"'
        + (' aria-current="true"' if route == surface.active_route else "") + "><span>" + _esc(label) + "</span></a>"
        for route, label in surface.nav_items
    )
    voices_html = "".join(_render_voice_card(v, surface.csrf_nonce) for v in surface.voices)
    script_tag = f'<script src="{_esc(refraction_js_src)}" defer></script>' if include_optional_refraction_js else ""
    return (
        '<!doctype html><html lang="zh-CN"><head><meta charset="utf-8">'
        '<meta name="viewport" content="width=device-width,initial-scale=1">'
        '<title>' + _esc(surface.brand_title) + ' · ' + _esc(surface.hero_heading) + '</title>'
        '<style>' + css_text + '</style></head>'
        '<body class="xw-ambient-ground">'
        '<header class="xw-topbar xw-glass-chrome" data-xw-refract="1">'
        '<div class="xw-brand xw-chrome-item"><strong>' + _esc(surface.brand_title) + '</strong>'
        '<span>' + _esc(surface.brand_subtitle) + '</span></div>'
        '<div class="xw-capsule-track">' + tabs + '</div></header>'
        '<div class="xw-shell">'
        '<nav class="xw-sidebar xw-glass-chrome" aria-label="Workspace Voices">' + side_links + '</nav>'
        '<main class="xw-polyphonic-canvas">'
        '<div class="xw-hero-header"><h1>' + _esc(surface.hero_heading) + '</h1>'
        '<p>' + _esc(surface.hero_summary) + '</p></div>'
        '<div class="xw-voice-lanes">' + voices_html + '</div>'
        '</main></div>' + script_tag + '</body></html>'
    )


def parse_web_form_post(form_fields: dict[str, str], *, actor_external_id: str) -> HeadlessActionIntent:
    reserved = {"intent_code", "target_id", "csrf_nonce"}
    clean_values = {k: str(v) for k, v in form_fields.items() if k not in reserved}
    return HeadlessActionIntent(
        intent_code=str(form_fields.get("intent_code", "")),
        channel="WEB_DASHBOARD",
        actor_external_id=actor_external_id,
        target_id=str(form_fields.get("target_id", "")),
        form_values=clean_values,
        raw_meta={"csrf_nonce": str(form_fields.get("csrf_nonce", ""))},
    )


"""Feishu Interactive Card Schema 2.0 Bidirectional Adapter for Xuanwu Headless UI.

Respects DELTA_M1 Non-Correspondence Guardrails:
- Never fakes CSS backdrop-filter in Feishu; maps Chrome vs Content to subtle v2.0 header + clean body.
- Maps Asawa Unit -> LocalGroup -> Whole onto column_set metric capsules + collapsible_panel secondary voices.
- Enforces max 1 accented button (primary_filled or danger_filled) per action bar and zero raw enum codes.
- Wires v2.0 form + input boxes (supporting atomic typed feedback input submission) to card.action.trigger.
"""


from typing import Any
# inline headless_ir
# (


_FEISHU_BTN_TYPE = {
    "primary": "primary_filled",
    "destructive": "danger_filled",
    "neutral": "default",
}


def _build_metric_columns(metrics: tuple[MetricUnit, ...]) -> dict[str, Any]:
    cols = [
        {
            "tag": "column",
            "width": "weighted",
            "weight": 1,
            "elements": [
                {
                    "tag": "markdown",
                    "content": f"<font color='grey'>{m.label}</font>\n**{m.value}**"
                    + (f"\n<font color='grey'>{m.sublabel}</font>" if m.sublabel else ""),
                }
            ],
        }
        for m in metrics[:4]
    ]
    return {"tag": "column_set", "flex_mode": "bisect", "background_style": "grey", "columns": cols}


def _build_action_elements(voice: PolyphonicVoiceSection, surface_id: str) -> list[dict[str, Any]]:
    if not voice.inputs and not voice.actions:
        return []
    seen_accent = False
    buttons: list[dict[str, Any]] = []
    for idx, act in enumerate(voice.actions):
        btype = _FEISHU_BTN_TYPE.get(act.role, "default")
        if btype != "default" and seen_accent:
            btype = "default"
        if btype != "default":
            seen_accent = True
        btn: dict[str, Any] = {
            "tag": "button",
            "name": f"btn_{voice.voice_id}_{idx}",
            "text": {"tag": "plain_text", "content": act.label_zh},
            "type": btype,
            "value": {
                "surface_id": surface_id,
                "voice_id": voice.voice_id,
                "intent_code": act.intent_code,
                "label": act.label_zh,
                "target_id": act.target_id,
                **act.extra_payload,
            },
        }
        if voice.inputs:
            btn["form_action_type"] = "submit"
        buttons.append(btn)

    if not voice.inputs:
        return buttons

    form_els: list[dict[str, Any]] = [
        {
            "tag": "input",
            "name": inp.name,
            "placeholder": {"tag": "plain_text", "content": inp.placeholder},
            "width": "fill",
        }
        for inp in voice.inputs
    ]
    form_els.extend(buttons)
    return [{"tag": "form", "name": f"form_{voice.voice_id}", "elements": form_els}]


def _compile_voice_elements(voice: PolyphonicVoiceSection, surface_id: str) -> list[dict[str, Any]]:
    inner: list[dict[str, Any]] = []
    if voice.metrics:
        inner.append(_build_metric_columns(voice.metrics))
    if voice.records:
        lines = [
            f"**{r.title}**" + (f" · {r.badge}" if r.badge else "")
            + (f"\n<font color='grey'>{r.meta}</font>" if r.meta else "")
            for r in voice.records
        ]
        inner.append({"tag": "markdown", "content": "\n\n".join(lines)})
    if voice.fold_detail_lines:
        inner.append({
            "tag": "collapsible_panel",
            "expanded": False,
            "header": {"title": {"tag": "plain_text", "content": voice.fold_detail_title or "查看观测与血缘明细"}},
            "elements": [{"tag": "markdown", "content": "\n".join(f"- {ln}" for ln in voice.fold_detail_lines)}],
        })
    inner.extend(_build_action_elements(voice, surface_id))

    if voice.priority == "secondary":
        return [{
            "tag": "collapsible_panel",
            "expanded": False,
            "header": {"title": {"tag": "plain_text", "content": f"{voice.title_zh}（{voice.voice_tag}）"}},
            "elements": inner,
        }]

    headed: list[dict[str, Any]] = [
        {"tag": "markdown", "content": f"**{voice.title_zh}** <font color='grey'>｜{voice.voice_tag}</font>"}
    ]
    headed.extend(inner)
    return headed


def compile_surface_to_feishu_card_v2(
    surface: PolyphonicWorkspaceSurface,
    *,
    header_template: str = "wathet",
) -> dict[str, Any]:
    elements: list[dict[str, Any]] = []
    if surface.hero_summary:
        elements.append({"tag": "markdown", "content": surface.hero_summary})
    for voice in surface.voices:
        elements.extend(_compile_voice_elements(voice, surface.surface_id))
    return {
        "schema": "2.0",
        "config": {"wide_screen_mode": True, "update_multi": True},
        "header": {
            "template": header_template,
            "title": {"tag": "plain_text", "content": surface.hero_heading},
            "subtitle": {"tag": "plain_text", "content": f"{surface.brand_title} · {surface.brand_subtitle}"},
        },
        "body": {"elements": elements},
    }


def normalize_feishu_card_callback_to_intent(payload: dict[str, Any]) -> HeadlessActionIntent:
    """Normalize inbound Feishu Interactive Card Schema 2.0 action callbacks into HeadlessActionIntent."""
    event = payload.get("event") if isinstance(payload.get("event"), dict) else payload
    operator = event.get("operator") if isinstance(event.get("operator"), dict) else {}
    open_id = str(operator.get("open_id") or payload.get("open_id") or "")
    action = event.get("action") if isinstance(event.get("action"), dict) else {}
    val = action.get("value") if isinstance(action.get("value"), dict) else {}
    form_val = action.get("form_value") if isinstance(action.get("form_value"), dict) else {}
    clean_form = {str(k): str(v) for k, v in form_val.items() if v is not None}
    inline_input = action.get("input_value")
    if isinstance(inline_input, str) and inline_input.strip():
        clean_form.setdefault("feedback_supplement", inline_input.strip())
    return HeadlessActionIntent(
        intent_code=str(val.get("intent_code", "")),
        channel="FEISHU_CARD_V2",
        actor_external_id=open_id,
        target_id=str(val.get("target_id", "")),
        form_values=clean_form,
        raw_meta={"surface_id": val.get("surface_id", ""), "voice_id": val.get("voice_id", "")},
    )
