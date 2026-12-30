#!/usr/bin/env python3
# SPDX-License-Identifier: LicenseRef-XCSOA-Individual-Independent-Professional-Use-0.1.0
"""Deterministic Xuanwu ECD Aesthetic, Apple Liquid Glass HIG, UX Microcopy & Centroid Auditor.

Checks:
1. HTML/CSS static HIG rules: Chrome-vs-Content glass separation, color rationing (<=1 primary CTA/bar),
   font-weight >= 400, mandatory @supports and prefers-reduced-transparency fallbacks.
2. UX Microcopy Cleanroom rules (Operate-mode clarity):
   - 0 `U+60A8` stiff honorifics, 0 Emoji/Dingbats, 0 ASCII `...` ellipsis on primary UI controls
   - 0 raw engineering tokens (ports, file extensions, SQLite pragmas, developer stubs) on primary buttons/titles.
3. Feishu Card v2.0 JSON rules: schema == '2.0', <=1 filled primary/danger button per action group,
   no raw internal enum codes in user-facing text.
4. Screenshot spatial math (Chen Xuanwu Portfolio P28-P34): active negative-space breathing ratio (0.25..0.85),
   Projected Visual Weight Centroid (cx, cy), and 1st-99th Percentile Robust Geometric Extent Centre (rgx, rgy).
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path
from typing import Any

INTERNAL_CODE_RE = re.compile(r"^[A-Z][A-Z0-9_]*:[A-Za-z0-9_.:-]+$")
KNOWN_INTERNAL_CODES = frozenset({
    "CONTINUE_SAME_WORK",
    "HANDOFF_NEW_STAGE",
    "START_FRESH_WORK",
    "DEFER_MORNING",
    "PICK_NONE_NEW",
})

PRIMARY_UI_TAG_RE = re.compile(
    r"<(?:button|h[1-4])[^>]*>(.*?)</(?:button|h[1-4])>",
    flags=re.DOTALL | re.I,
)
HTML_TAG_STRIP_RE = re.compile(r"<[^>]+>")
EMOJI_RE = re.compile(r"[\U0001F000-\U0001FAFF\u2600-\u27BF]")
PRIMARY_TECH_LEAK_RE = re.compile(
    r"(?::(?:8000|1234|18790|8765|8766|48776)\b|mode=ro|immutable=1|"
    r"\.(?:json|jsonl|sqlite|html)\b|ATTEMPT_PENDING|"
    r"onboarding_completed|测试预留函数|增量注水|一键热更覆盖)"
)


def _append_if(violations: list[str], cond: bool, code: str) -> None:
    if cond:
        violations.append(code)


def _extract_primary_ui_labels(html_text: str) -> list[str]:
    raw_blocks = PRIMARY_UI_TAG_RE.findall(html_text)
    cleaned = [HTML_TAG_STRIP_RE.sub("", blk).strip() for blk in raw_blocks]
    return [txt for txt in cleaned if txt]


def audit_microcopy_cleanroom(html_text: str) -> dict[str, Any]:
    if not html_text:
        return {"passed": True, "skipped": True, "violations": []}
    labels = _extract_primary_ui_labels(html_text)
    joined_labels = "\n".join(labels)
    tech_hits = sorted(set(PRIMARY_TECH_LEAK_RE.findall(joined_labels)))
    emoji_hits = sorted(set(EMOJI_RE.findall(joined_labels)))
    violations: list[str] = []
    _append_if(violations, "\u60a8" in joined_labels, "FORBIDDEN_HONORIFIC_U60A8")
    _append_if(violations, len(emoji_hits) > 0, f"FORBIDDEN_EMOJI_OR_DINGBAT:{emoji_hits}")
    _append_if(violations, len(tech_hits) > 0, f"RAW_TECH_LEAK_ON_PRIMARY_UI:{tech_hits}")
    _append_if(violations, "..." in joined_labels, "ASCII_ELLIPSIS_ON_PRIMARY_UI_USE_U2026")
    return {
        "passed": len(violations) == 0,
        "primary_label_count": len(labels),
        "violations": violations,
    }


def _audit_dom_glass_and_bars(html_text: str, checks: dict[str, bool], violations: list[str]) -> None:
    if not html_text:
        return
    frosted_cards = bool(re.search(r'class="[^"]*xw-content-card[^"]*xw-glass-chrome', html_text))
    checks["dom_no_glass_on_content_cards"] = not frosted_cards
    _append_if(violations, frosted_cards, "DOM_CONTENT_CARD_HAS_GLASS_CHROME_CLASS")
    bars = re.findall(r'<div class="xw-action-bar"[^>]*>(.*?)</div>', html_text, flags=re.DOTALL)
    over_tinted = sum(1 for bar in bars if len(re.findall(r"xw-btn-primary", bar)) > 1)
    checks["max_one_primary_cta_per_bar"] = over_tinted == 0
    _append_if(violations, over_tinted > 0, f"COLOR_RATIONING_EXCEEDED:{over_tinted}_bars")


def audit_css_and_html(css_text: str, html_text: str = "") -> dict[str, Any]:
    violations: list[str] = []
    checks: dict[str, bool] = {}
    has_supports = "@supports not" in css_text and "backdrop-filter" in css_text
    has_reduced = "prefers-reduced-transparency" in css_text
    card_blocks = re.findall(r"\.xw-content-card\s*\{([^}]*)\}", css_text, flags=re.DOTALL)
    card_frosted = any("backdrop-filter" in blk for blk in card_blocks)
    light_weights = re.findall(r"font-weight\s*:\s*([123]00|thin|extralight|light)\b", css_text, flags=re.I)

    checks["has_supports_opaque_fallback"] = has_supports
    checks["has_reduced_transparency_fallback"] = has_reduced
    checks["content_layer_unfrosted"] = not card_frosted
    checks["no_light_font_weights"] = len(light_weights) == 0

    _append_if(violations, not has_supports, "MISSING_SUPPORTS_OPAQUE_FALLBACK")
    _append_if(violations, not has_reduced, "MISSING_REDUCED_TRANSPARENCY_MEDIA_QUERY")
    _append_if(violations, card_frosted, "CONTENT_CARD_FROSTED_VIOLATION")
    _append_if(violations, len(light_weights) > 0, f"LIGHT_FONT_WEIGHT_FORBIDDEN:{light_weights}")
    _audit_dom_glass_and_bars(html_text, checks, violations)
    return {"passed": len(violations) == 0, "checks": checks, "violations": violations}


def _record_feishu_text(node: dict[str, Any], texts: list[str]) -> None:
    tag = node.get("tag")
    btn_txt = ((node.get("text") or {}).get("content") or "").strip() if tag == "button" else ""
    body_txt = str(node.get("content") or "").strip() if tag in ("markdown", "plain_text", "div") else ""
    chosen = btn_txt or body_txt
    if chosen:
        texts.append(chosen)


def _walk_feishu_children(node: dict[str, Any], texts: list[str], action_groups: list[list[str]]) -> int:
    children = node.get("elements") or node.get("columns") or []
    valid_children = children if isinstance(children, list) else []
    btn_types = [str(ch.get("type", "default")) for ch in valid_children if isinstance(ch, dict) and ch.get("tag") == "button"]
    if btn_types:
        action_groups.append(btn_types)
    total = sum(_collect_feishu_nodes(ch, texts, action_groups) for ch in valid_children)
    nested = [node.get(k) for k in ("header", "body", "title") if isinstance(node.get(k), (dict, list))]
    return total + sum(_collect_feishu_nodes(sub, texts, action_groups) for sub in nested)


def _collect_feishu_nodes(node: Any, texts: list[str], action_groups: list[list[str]]) -> int:
    if isinstance(node, list):
        return sum(_collect_feishu_nodes(item, texts, action_groups) for item in node)
    if not isinstance(node, dict):
        return 0
    is_collapsible = 1 if node.get("tag") == "collapsible_panel" else 0
    _record_feishu_text(node, texts)
    return is_collapsible + _walk_feishu_children(node, texts, action_groups)


def audit_feishu_card_v2(card: dict[str, Any]) -> dict[str, Any]:
    violations: list[str] = []
    _append_if(violations, card.get("schema") != "2.0", "FEISHU_SCHEMA_2_0_REQUIRED")
    texts: list[str] = []
    action_groups: list[list[str]] = []
    collapsibles = _collect_feishu_nodes(card, texts, action_groups)
    over_accented = [
        grp for grp in action_groups
        if sum(1 for t in grp if t in ("primary", "primary_filled", "danger", "danger_filled")) > 1
    ]
    leaked_codes = [t for t in texts if t in KNOWN_INTERNAL_CODES or bool(INTERNAL_CODE_RE.match(t))]
    _append_if(violations, len(over_accented) > 0, f"FEISHU_BAR_TOO_MANY_ACCENT_BUTTONS:{over_accented}")
    _append_if(violations, len(leaked_codes) > 0, f"RAW_INTERNAL_CODE_EXPOSED:{leaked_codes}")
    return {
        "passed": len(violations) == 0,
        "schema": card.get("schema"),
        "collapsible_panels": collapsibles,
        "action_group_count": len(action_groups),
        "violations": violations,
    }


def audit_image_spatial_balance(image_path: Path) -> dict[str, Any]:
    from PIL import Image
    import numpy as np

    img = Image.open(image_path).convert("RGB")
    arr = np.asarray(img, dtype=np.float32)
    h, w, _ = arr.shape
    border = np.concatenate([arr[0, :, :], arr[-1, :, :], arr[:, 0, :], arr[:, -1, :]], axis=0)
    ground_rgb = np.median(border, axis=0)
    dist = np.linalg.norm(arr - ground_rgb[None, None, :], axis=2)
    salient_mask = dist > 14.0
    negative_space_ratio = round(1.0 - float(np.mean(salient_mask)), 4)
    ys, xs = np.nonzero(salient_mask)
    if len(xs) < 20:
        return {
            "passed": False,
            "violations": ["INSUFFICIENT_FOREGROUND_STRUCTURE"],
            "negative_space_ratio": negative_space_ratio,
        }
    weights = dist[ys, xs]
    cx = float(np.sum(xs * weights) / np.sum(weights))
    cy = float(np.sum(ys * weights) / np.sum(weights))
    rgx = (float(np.percentile(xs, 1)) + float(np.percentile(xs, 99))) / 2.0
    rgy = (float(np.percentile(ys, 1)) + float(np.percentile(ys, 99))) / 2.0
    norm_offset = float((((cx - rgx) / max(1.0, w)) ** 2 + ((cy - rgy) / max(1.0, h)) ** 2) ** 0.5)
    violations: list[str] = []
    _append_if(violations, not (0.25 <= negative_space_ratio <= 0.85), f"NEGATIVE_SPACE_OUT_OF_BAND:{negative_space_ratio}")
    _append_if(violations, norm_offset > 0.28, f"VISUAL_WEIGHT_SEVERELY_UNBALANCED:{norm_offset:.4f}")
    return {
        "passed": len(violations) == 0,
        "dimensions": [w, h],
        "negative_space_ratio": negative_space_ratio,
        "projected_weight_centroid": [round(cx, 2), round(cy, 2)],
        "robust_extent_centre_1_99": [round(rgx, 2), round(rgy, 2)],
        "implied_centre_normalized_offset": round(norm_offset, 4),
        "violations": violations,
    }


def _resolve_css_and_html(css_arg: Path | None, html_arg: Path | None) -> tuple[str, str]:
    css_txt = css_arg.read_text(encoding="utf-8") if css_arg else ""
    html_txt = html_arg.read_text(encoding="utf-8") if html_arg else ""
    if not css_txt and html_txt:
        blocks = re.findall(r"<style[^>]*>(.*?)</style>", html_txt, flags=re.DOTALL | re.I)
        css_txt = "\n".join(blocks)
    return css_txt, html_txt


def _run_web_checks(args: argparse.Namespace, report: dict[str, Any]) -> None:
    if not (args.css or args.html):
        return
    css_txt, html_txt = _resolve_css_and_html(args.css, args.html)
    hig_res = audit_css_and_html(css_txt, html_txt)
    copy_res = audit_microcopy_cleanroom(html_txt)
    report["web_hig_audit"] = hig_res
    report["microcopy_cleanroom_audit"] = copy_res
    report["overall_passed"] = report["overall_passed"] and hig_res["passed"] and copy_res["passed"]


def _run_feishu_and_image_checks(args: argparse.Namespace, report: dict[str, Any]) -> None:
    if args.feishu_card:
        data = json.loads(args.feishu_card.read_text(encoding="utf-8"))
        cards = data if isinstance(data, list) else [data]
        card_reports = [audit_feishu_card_v2(c) for c in cards]
        report["feishu_v2_audit"] = card_reports
        report["overall_passed"] = report["overall_passed"] and all(r["passed"] for r in card_reports)
    if args.image:
        ires = audit_image_spatial_balance(args.image)
        report["spatial_centroid_audit"] = ires
        report["overall_passed"] = report["overall_passed"] and ires["passed"]


def main() -> int:
    parser = argparse.ArgumentParser(description="Audit Xuanwu Liquid Glass HIG, Microcopy & Spatial Centroid.")
    parser.add_argument("--css", type=Path)
    parser.add_argument("--html", type=Path)
    parser.add_argument("--feishu-card", type=Path)
    parser.add_argument("--image", type=Path)
    args = parser.parse_args()
    report: dict[str, Any] = {"overall_passed": True}
    _run_web_checks(args, report)
    _run_feishu_and_image_checks(args, report)
    print(json.dumps(report, ensure_ascii=False, indent=2))
    return 0 if report["overall_passed"] else 1


if __name__ == "__main__":
    sys.exit(main())
