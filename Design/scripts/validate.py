"""Validate an HTML or PowerPoint asset against the tokens in Design/tokens/.

Usage:
    python3 Design/scripts/validate.py path/to/asset.html [more files ...]
    python3 Design/scripts/validate.py --strict deck.pptx

Flags every colour that is not a hex value in tokens/colors.json, every font
family not in tokens/typography.json, and every explicit font weight not in
the approved set. Approved sets are read from the token files at run time, so
the script carries no brand values of its own.

HTML (.html, .htm, .css, .svg) needs only the standard library. It checks hex
colours, rgb()/rgba() colours, font-family declarations, and font-weight
declarations. Values written as CSS custom properties (var(--token)) are
treated as compliant, because the token layer is where they resolve; the
:root block that defines them is checked like any other CSS.

PowerPoint (.pptx) needs python-pptx (pip install python-pptx). It checks text
run fonts and colours, shape fills, and line colours on every slide.

Exits 0 by default, so the report is informational. With --strict it exits 1
when any violation is found. If tokens/ has no colours or fonts defined yet,
the script says so and skips that check rather than flagging everything.
"""

from __future__ import annotations

import argparse
import re
import sys
from dataclasses import dataclass
from pathlib import Path

DESIGN_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(DESIGN_ROOT / "tokens"))

from theme import theme  # noqa: E402

APPROVED_HEXES = theme.all_color_hexes()
APPROVED_FONTS = {f.lower() for f in theme.approved_font_families()}
APPROVED_WEIGHTS = theme.approved_weights()

# Generic families and keywords that are never brand choices.
CSS_GENERIC_FONTS = {
    "serif", "sans-serif", "monospace", "cursive", "fantasy", "system-ui",
    "ui-sans-serif", "ui-serif", "ui-monospace", "ui-rounded", "emoji", "math",
    "-apple-system", "blinkmacsystemfont", "inherit", "initial", "unset", "revert",
}
NEUTRAL_HEXES = {"FFFFFF", "000000"}  # pure white and black; see --no-neutral-pass

HEX_RE = re.compile(r"#([0-9A-Fa-f]{8}|[0-9A-Fa-f]{6}|[0-9A-Fa-f]{3,4})\b")
RGB_RE = re.compile(r"rgba?\(\s*(\d{1,3})\s*[, ]\s*(\d{1,3})\s*[, ]\s*(\d{1,3})")
FAMILY_RE = re.compile(r"font-family\s*:\s*([^;}<>]+)", re.I)
WEIGHT_RE = re.compile(r"font-weight\s*:\s*(\d{3})", re.I)
FONT_ATTR_RE = re.compile(r"font-family=\"([^\"]+)\"", re.I)


@dataclass
class Violation:
    where: str
    kind: str
    found: str

    def format(self) -> str:
        return f"  [{self.where}] {self.kind}: {self.found}"


def _norm_hex(raw: str) -> str:
    h = raw.upper()
    if len(h) in (3, 4):
        h = "".join(c * 2 for c in h[:3])
    return h[:6]


def _hex_ok(h: str, neutral_pass: bool) -> bool:
    return h in APPROVED_HEXES or (neutral_pass and h in NEUTRAL_HEXES)


def _families(decl: str) -> list[str]:
    return [p.strip().strip("\"'") for p in decl.split(",") if p.strip()]


def validate_text(path: Path, neutral_pass: bool) -> list[Violation]:
    out: list[Violation] = []
    for lineno, line in enumerate(path.read_text(encoding="utf-8", errors="ignore").splitlines(), 1):
        where = f"line {lineno}"
        if APPROVED_HEXES:
            for m in HEX_RE.finditer(line):
                h = _norm_hex(m.group(1))
                if not _hex_ok(h, neutral_pass):
                    out.append(Violation(where, "colour", f"#{m.group(1)}"))
            for m in RGB_RE.finditer(line):
                r, g, b = (int(x) for x in m.groups())
                h = f"{r:02X}{g:02X}{b:02X}"
                if not _hex_ok(h, neutral_pass):
                    out.append(Violation(where, "colour", f"{m.group(0)}) = #{h}"))
        if APPROVED_FONTS:
            decls = [m.group(1) for m in FAMILY_RE.finditer(line)]
            decls += [m.group(1) for m in FONT_ATTR_RE.finditer(line)]
            for decl in decls:
                if "var(" in decl:
                    continue
                for fam in _families(decl):
                    if fam.lower() not in APPROVED_FONTS and fam.lower() not in CSS_GENERIC_FONTS:
                        out.append(Violation(where, "font family", fam))
        if APPROVED_WEIGHTS:
            for m in WEIGHT_RE.finditer(line):
                if int(m.group(1)) not in APPROVED_WEIGHTS:
                    out.append(Violation(where, "font weight", m.group(1)))
    return out


def validate_pptx(path: Path, neutral_pass: bool) -> list[Violation]:
    try:
        from pptx import Presentation
        from pptx.enum.shapes import MSO_SHAPE_TYPE
    except ImportError:
        return [Violation("file", "skipped", "python-pptx is not installed (pip install python-pptx)")]

    out: list[Violation] = []

    def rgb_of(getter) -> str | None:
        try:
            rgb = getter()
            return str(rgb).upper() if rgb is not None else None
        except (AttributeError, KeyError, TypeError):
            return None

    def check_hex(h: str | None, where: str, kind: str) -> None:
        if h and APPROVED_HEXES and not _hex_ok(h, neutral_pass):
            out.append(Violation(where, kind, f"#{h}"))

    def walk(shapes, slide_no: int, prefix: str = "") -> None:
        for i, shape in enumerate(shapes):
            where = f"slide {slide_no} {prefix}shape #{i} ({getattr(shape, 'name', '')!r})"
            try:
                is_group = shape.shape_type == MSO_SHAPE_TYPE.GROUP
            except NotImplementedError:
                is_group = False
            if is_group:
                walk(shape.shapes, slide_no, prefix=f"{where} > ")
                continue
            if getattr(shape, "has_text_frame", False):
                for para in shape.text_frame.paragraphs:
                    for run in para.runs:
                        fam = run.font.name
                        if fam and APPROVED_FONTS and fam.lower() not in APPROVED_FONTS:
                            out.append(Violation(where, "font family", fam))
                        check_hex(rgb_of(lambda: run.font.color.rgb), where, "text colour")
            check_hex(rgb_of(lambda: shape.fill.fore_color.rgb), where, "shape fill")
            check_hex(rgb_of(lambda: shape.line.color.rgb), where, "line colour")

    prs = Presentation(str(path))
    for n, slide in enumerate(prs.slides, start=1):
        walk(slide.shapes, n)
    return out


def main() -> int:
    parser = argparse.ArgumentParser(description="Check an asset against Design/tokens/.")
    parser.add_argument("paths", nargs="+", type=Path)
    parser.add_argument("--strict", action="store_true", help="exit 1 if any violation is found")
    parser.add_argument("--no-neutral-pass", action="store_true",
                        help="flag pure white and black unless they are tokens")
    args = parser.parse_args()
    neutral_pass = not args.no_neutral_pass

    print(f"Colours loaded:  {len(APPROVED_HEXES)} from tokens/colors.json")
    print(f"Fonts loaded:    {sorted(APPROVED_FONTS) or 'none'}")
    print(f"Weights loaded:  {sorted(APPROVED_WEIGHTS) or 'none'}")
    if not APPROVED_HEXES:
        print("!! No colours defined in tokens/colors.json; colour check skipped. See Design/README.md.")
    if not APPROVED_FONTS:
        print("!! No fonts defined in tokens/typography.json; font check skipped. See Design/README.md.")
    print()

    total = 0
    for path in args.paths:
        if not path.exists():
            print(f"!! {path}: not found")
            continue
        suffix = path.suffix.lower()
        if suffix == ".pptx":
            violations = validate_pptx(path, neutral_pass)
        elif suffix in (".html", ".htm", ".css", ".svg"):
            violations = validate_text(path, neutral_pass)
        else:
            print(f"!! {path}: unsupported type {suffix}")
            continue
        print(f"--- {path}")
        if not violations:
            print("  (no violations)")
        for v in violations:
            print(v.format())
        total += len(violations)
        print()

    print(f"TOTAL: {total} violation(s) across {len(args.paths)} file(s)")
    return 1 if args.strict and total else 0


if __name__ == "__main__":
    sys.exit(main())
