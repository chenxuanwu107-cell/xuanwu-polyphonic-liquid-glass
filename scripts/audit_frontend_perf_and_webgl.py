#!/usr/bin/env python3
# SPDX-License-Identifier: LicenseRef-XCSOA-Individual-Independent-Professional-Use-0.1.0
"""Deterministic Xuanwu Frontend Performance, WebGL Lifecycle & Cleanroom Auditor.

Zero external dependencies (Python 3.10+ stdlib only).
- 0 `elif` statements
- <= 4 AST control-flow branches per function
- 0 bare `except` clauses
"""
from __future__ import annotations

import argparse
import hashlib
import json
import re
import sys
from pathlib import Path
from types import MappingProxyType
from typing import Any

BUDGETS = MappingProxyType({
    "max_backdrop_filter_rules": 16,
    "max_filter_blur_rules": 10,
    "max_dpr_cap": 2.0,
    "max_unpaired_intervals": 0,
})

RE_BACKDROP = re.compile(r"(?<!-webkit-)backdrop-filter\s*:\s*(?!none\b)[^;\n}]+", re.I)
RE_FILTER_BLUR = re.compile(r"(?<!backdrop-)filter\s*:\s*[^;\n}]*blur\([^)]*\)", re.I)
RE_DPR_RAW = re.compile(r"window\.devicePixelRatio")
RE_DPR_CLAMP = re.compile(r"Math\.min\([^)]*devicePixelRatio[^)]*,\s*([0-9.]+)\s*\)")
RE_INFINITE_ANIM = re.compile(r"animation\s*:\s*[^;\n}]*\binfinite\b", re.I)
RE_ROOT_SETPROP = re.compile(r"documentElement\.style\.setProperty\s*\(")
RE_ELSE_IF = re.compile(r"\belse\s+if\b")
RE_CREATE_STYLE = re.compile(r"createElement\s*\(\s*['\"]style['\"]\s*\)")


def _read_text(path: Path) -> str:
    return path.read_text(encoding="utf-8", errors="ignore")


def _extract_style_blocks(html_text: str) -> str:
    blocks = re.findall(r"<style[^>]*>(.*?)</style>", html_text, flags=re.DOTALL | re.I)
    return "\n".join(blocks)


def _append_if(violations: list[str], cond: bool, code: str) -> None:
    if cond:
        violations.append(code)


def check_blur_stacking_budget(css_text: str, max_backdrop: int = 16) -> dict[str, Any]:
    bf_hits = len(RE_BACKDROP.findall(css_text))
    fb_hits = len(RE_FILTER_BLUR.findall(css_text))
    violations: list[str] = []
    _append_if(violations, bf_hits > max_backdrop, f"BACKDROP_FILTER_BUDGET_EXCEEDED:{bf_hits}>{max_backdrop}")
    _append_if(
        violations,
        fb_hits > BUDGETS["max_filter_blur_rules"],
        f"FILTER_BLUR_BUDGET_EXCEEDED:{fb_hits}>{BUDGETS['max_filter_blur_rules']}",
    )
    return {
        "passed": len(violations) == 0,
        "backdrop_filter_active_count": bf_hits,
        "filter_blur_count": fb_hits,
        "violations": violations,
    }


def check_dpr_clamping(code_text: str) -> dict[str, Any]:
    raw_hits = len(RE_DPR_RAW.findall(code_text))
    clamps = [float(v) for v in RE_DPR_CLAMP.findall(code_text)]
    over_cap = [c for c in clamps if c > BUDGETS["max_dpr_cap"]]
    violations: list[str] = []
    _append_if(violations, raw_hits > 0 and len(clamps) == 0, "UNCLAMPED_DEVICE_PIXEL_RATIO")
    _append_if(violations, len(over_cap) > 0, f"DPR_CAP_EXCEEDS_MAX:{over_cap}")
    return {
        "passed": len(violations) == 0,
        "raw_dpr_refs": raw_hits,
        "clamped_caps": clamps,
        "violations": violations,
    }


def _count_token(text: str, pattern: str) -> int:
    return len(re.findall(pattern, text))


def check_lifecycle_parity(code_text: str) -> dict[str, Any]:
    counts = {
        "raf": _count_token(code_text, r"\brequestAnimationFrame\s*\("),
        "caf": _count_token(code_text, r"\bcancelAnimationFrame\s*\("),
        "set_interval": _count_token(code_text, r"\bsetInterval\s*\("),
        "clear_interval": _count_token(code_text, r"\bclearInterval\s*\("),
        "lose_context": _count_token(code_text, r"loseContext|webglcontextlost"),
        "dispose": _count_token(code_text, r"\.dispose\s*\("),
        "visibilitychange": _count_token(code_text, r"visibilitychange"),
    }
    unpaired_intervals = max(0, counts["set_interval"] - counts["clear_interval"])
    violations: list[str] = []
    _append_if(violations, counts["raf"] > 0 and counts["caf"] == 0, "RAF_WITHOUT_CAF")
    _append_if(violations, unpaired_intervals > 0, f"UNPAIRED_SET_INTERVAL:{unpaired_intervals}")
    _append_if(violations, counts["raf"] > 0 and counts["visibilitychange"] == 0, "MISSING_VISIBILITY_PAUSE_GATE")
    _append_if(
        violations,
        "getcontext('webgl" in code_text.lower().replace('"', "'") and counts["lose_context"] == 0,
        "WEBGL_MISSING_LOSE_CONTEXT",
    )
    return {"passed": len(violations) == 0, "counts": counts, "violations": violations}


def check_infinite_animations(css_text: str) -> dict[str, Any]:
    inf_hits = len(RE_INFINITE_ANIM.findall(css_text))
    has_reduced = "prefers-reduced-motion" in css_text
    has_pause_state = "animation-play-state" in css_text
    violations: list[str] = []
    _append_if(violations, inf_hits > 0 and not has_reduced, "INFINITE_ANIM_MISSING_REDUCED_MOTION")
    _append_if(violations, inf_hits > 0 and not has_pause_state, "INFINITE_ANIM_MISSING_PAUSE_STATE_GATE")
    return {
        "passed": len(violations) == 0,
        "infinite_animation_count": inf_hits,
        "has_reduced_motion": has_reduced,
        "has_play_state_pause": has_pause_state,
        "violations": violations,
    }


def check_root_css_var_mutations(code_text: str) -> dict[str, Any]:
    hits = len(RE_ROOT_SETPROP.findall(code_text))
    violations: list[str] = []
    _append_if(violations, hits > 0, f"ROOT_STYLE_SET_PROPERTY_REFLOW_HAZARD:{hits}")
    return {"passed": len(violations) == 0, "root_set_property_count": hits, "violations": violations}


def check_webview2_refraction_guard(refract_js: str) -> dict[str, Any]:
    has_disp = "feDisplacementMap" in refract_js
    deny_edg = bool(re.search(r"!/[^/\n]*Edg\\?/[^/\n]*/\.test\(|excludeEdge|isPureChromium", refract_js))
    violations: list[str] = []
    _append_if(violations, has_disp and not deny_edg, "WEBVIEW2_EDGE_SVG_DISPLACEMENT_UNGUARDED")
    return {
        "passed": len(violations) == 0,
        "has_fe_displacement_map": has_disp,
        "has_edg_deny_guard": deny_edg,
        "violations": violations,
    }


def check_cleanroom_text(code_text: str) -> dict[str, Any]:
    else_if_hits = len(RE_ELSE_IF.findall(code_text))
    create_style_hits = len(RE_CREATE_STYLE.findall(code_text))
    hon_hits = code_text.count("\u60a8")
    violations: list[str] = []
    _append_if(violations, else_if_hits > 0, f"ELSE_IF_FORBIDDEN_USE_FROZEN_TABLE:{else_if_hits}")
    _append_if(violations, create_style_hits > 0, f"CREATE_ELEMENT_STYLE_FORBIDDEN:{create_style_hits}")
    _append_if(violations, hon_hits > 0, f"HONORIFIC_U60A8_FORBIDDEN:{hon_hits}")
    return {
        "passed": len(violations) == 0,
        "else_if_count": else_if_hits,
        "create_element_style_count": create_style_hits,
        "u60a8_count": hon_hits,
        "violations": violations,
    }


def _verify_single_anchor(repo_root: Path, rel_path: str, spec: dict[str, Any]) -> dict[str, Any]:
    target = repo_root / rel_path
    if not target.exists():
        return {"path": rel_path, "status": "MISSING", "passed": False}
    raw = target.read_bytes()
    digest = hashlib.sha256(raw).hexdigest()
    ok = len(raw) == int(spec["bytes"]) and digest == str(spec["sha256"])
    return {"path": rel_path, "bytes": len(raw), "sha256": digest, "passed": ok}


def check_frozen_anchors(repo_root: Path | None, anchors_json: Path | None) -> dict[str, Any]:
    if repo_root is None or anchors_json is None:
        return {"passed": True, "skipped": True, "anchors": []}
    anchors_map = json.loads(anchors_json.read_text(encoding="utf-8"))
    results = [_verify_single_anchor(repo_root, k, v) for k, v in anchors_map.items()]
    return {"passed": all(r["passed"] for r in results), "skipped": False, "anchors": results}


def _collect_text_bundle(paths: list[Path]) -> tuple[str, str]:
    css_parts: list[str] = []
    code_parts: list[str] = []
    for p in paths:
        txt = _read_text(p)
        css_parts.append(txt if p.suffix.lower() == ".css" else _extract_style_blocks(txt))
        code_parts.append(txt)
    return "\n".join(css_parts), "\n".join(code_parts)


def run_audit(
    targets: list[Path],
    refract_js: Path | None,
    repo_root: Path | None,
    anchors_json: Path | None,
    max_backdrop: int = 16,
) -> dict[str, Any]:
    css_text, code_text = _collect_text_bundle(targets)
    refract_text = _read_text(refract_js) if refract_js else ""
    report = {
        "blur_stacking": check_blur_stacking_budget(css_text, max_backdrop=max_backdrop),
        "dpr_clamping": check_dpr_clamping(code_text),
        "lifecycle_parity": check_lifecycle_parity(code_text),
        "infinite_animations": check_infinite_animations(css_text),
        "root_css_var_mutations": check_root_css_var_mutations(code_text),
        "webview2_refraction_guard": check_webview2_refraction_guard(refract_text),
        "cleanroom_rules": check_cleanroom_text(code_text),
        "frozen_anchors": check_frozen_anchors(repo_root, anchors_json),
    }
    report["overall_passed"] = all(v["passed"] for v in report.values() if isinstance(v, dict))
    return report


def _parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Xuanwu Frontend Perf, WebGL & Cleanroom Auditor")
    parser.add_argument("--targets", nargs="+", type=Path, required=True)
    parser.add_argument("--refraction-js", type=Path, default=None)
    parser.add_argument("--repo-root", type=Path, default=None)
    parser.add_argument("--frozen-anchors-json", type=Path, default=None)
    parser.add_argument("--max-backdrop-rules", type=int, default=16)
    return parser.parse_args()


def main() -> int:
    args = _parse_args()
    report = run_audit(
        args.targets,
        args.refraction_js,
        args.repo_root,
        args.frozen_anchors_json,
        max_backdrop=args.max_backdrop_rules,
    )
    print(json.dumps(report, ensure_ascii=False, indent=2))
    return 0 if report["overall_passed"] else 1


if __name__ == "__main__":
    sys.exit(main())
