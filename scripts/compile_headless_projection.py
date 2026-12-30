#!/usr/bin/env python3
# SPDX-License-Identifier: LicenseRef-XCSOA-Individual-Independent-Professional-Use-0.1.0
"""Compile a Xuanwu Headless PolyphonicSurfaceAST JSON simultaneously into:
1. Apple Liquid Glass Web/Local Dashboard HTML (--out-html)
2. Feishu Interactive Card Schema 2.0 JSON (--out-feishu)
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
SKILL_ROOT = HERE.parent
if str(HERE) not in sys.path:
    sys.path.insert(0, str(HERE))

from _headless_runtime import (  # noqa: E402
    compile_surface_to_feishu_card_v2,
    render_liquid_glass_page,
    surface_from_dict,
)


def main() -> int:
    parser = argparse.ArgumentParser(description="Compile Headless Polyphonic UI AST to Liquid Glass HTML & Feishu v2.0.")
    parser.add_argument("--input", required=True, type=Path, help="Path to PolyphonicWorkspaceSurface JSON")
    parser.add_argument("--out-html", type=Path, help="Output Apple Liquid Glass HTML path")
    parser.add_argument("--out-feishu", type=Path, help="Output Feishu Card Schema 2.0 JSON path")
    parser.add_argument("--enable-refraction-js", action="store_true")
    args = parser.parse_args()

    raw = json.loads(args.input.read_text(encoding="utf-8"))
    surface = surface_from_dict(raw)
    css_path = SKILL_ROOT / "assets" / "xuanwu-polyphonic-glass.css"
    css_text = css_path.read_text(encoding="utf-8")

    if args.out_html:
        html = render_liquid_glass_page(
            surface,
            css_text,
            include_optional_refraction_js=args.enable_refraction_js,
        )
        args.out_html.write_text(html, encoding="utf-8")

    if args.out_feishu:
        card = compile_surface_to_feishu_card_v2(surface)
        args.out_feishu.write_text(json.dumps(card, ensure_ascii=False, indent=2), encoding="utf-8")

    print(json.dumps({
        "status": "OK",
        "surface_id": surface.surface_id,
        "voices": len(surface.voices),
        "out_html": str(args.out_html) if args.out_html else None,
        "out_feishu": str(args.out_feishu) if args.out_feishu else None,
    }, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
