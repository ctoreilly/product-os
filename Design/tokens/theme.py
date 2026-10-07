"""Theme loader: parses the four token JSON files into one namespace.

Usage:
    import sys; sys.path.insert(0, "Design/tokens")
    from theme import theme
    theme.colors.primary.brand_primary   # "#RRGGBB" (whatever colors.json holds)
    theme.spacing.scale.s_5              # 24
    theme.all_color_hexes()              # {"RRGGBB", ...}

Token names are kebab-case in JSON and snake_case as attributes; dict access
with the original name also works: theme.colors["primary"]["brand-primary"].

A leaf entry is a dict holding one of hex, value, value_px, value_ms, weight,
or stack; the attribute returns that value directly. Keys that start with an
underscore are notes and are skipped. Empty values are skipped, so an unfilled
token file loads as an empty theme rather than failing.
"""

from __future__ import annotations

import json
import re
from pathlib import Path
from typing import Any

_TOKENS_DIR = Path(__file__).parent
_LEAF_KEYS = ("hex", "value", "value_px", "value_ms", "weight", "stack")
_HEX = re.compile(r"^#?([0-9A-Fa-f]{6}|[0-9A-Fa-f]{3})$")


def _is_note(key: str) -> bool:
    return key.startswith("_")


class _Namespace:
    def __init__(self, data: dict[str, Any]) -> None:
        self._raw = data
        for key, val in data.items():
            if _is_note(key):
                continue
            attr = key.replace("-", "_")
            if isinstance(val, dict):
                leaf = next((val[k] for k in _LEAF_KEYS if k in val), None)
                setattr(self, attr, leaf if leaf is not None else _Namespace(val))
            else:
                setattr(self, attr, val)

    def __getitem__(self, key: str) -> Any:
        return self._raw[key]

    def __contains__(self, key: str) -> bool:
        return key in self._raw

    def raw(self) -> dict[str, Any]:
        return self._raw


def _load(name: str) -> dict[str, Any]:
    path = _TOKENS_DIR / f"{name}.json"
    if not path.exists():
        return {}
    with path.open(encoding="utf-8") as fh:
        return json.load(fh)


def _normalize_hex(value: str) -> str | None:
    m = _HEX.match(value.strip())
    if not m:
        return None
    h = m.group(1).upper()
    if len(h) == 3:
        h = "".join(c * 2 for c in h)
    return h


def _first_family(stack: str) -> str | None:
    first = stack.split(",")[0].strip().strip("\"'")
    return first or None


class Theme:
    def __init__(self) -> None:
        self._data = {n: _load(n) for n in ("colors", "typography", "spacing", "motion")}
        self.colors = _Namespace(self._data["colors"])
        self.typography = _Namespace(self._data["typography"])
        self.spacing = _Namespace(self._data["spacing"])
        self.motion = _Namespace(self._data["motion"])

    def all_color_hexes(self) -> set[str]:
        """Every hex value in colors.json outside note keys, as uppercase RRGGBB."""
        found: set[str] = set()

        def walk(node: Any) -> None:
            if isinstance(node, dict):
                for key, val in node.items():
                    if _is_note(key):
                        continue
                    if key == "hex" and isinstance(val, str):
                        h = _normalize_hex(val)
                        if h:
                            found.add(h)
                    else:
                        walk(val)
            elif isinstance(node, list):
                for item in node:
                    walk(item)

        walk(self._data["colors"])
        return found

    def approved_font_families(self) -> set[str]:
        """approved_families plus the first family in each font_families stack."""
        typo = self._data["typography"]
        names = {n for n in typo.get("approved_families", []) if n}
        for key, entry in typo.get("font_families", {}).items():
            if _is_note(key) or not isinstance(entry, dict):
                continue
            fam = _first_family(entry.get("stack", ""))
            if fam:
                names.add(fam)
        return names

    def approved_weights(self) -> set[int]:
        typo = self._data["typography"]
        weights = {int(w) for w in typo.get("approved_weights", []) if w}
        for key, entry in typo.get("weights", {}).items():
            if not _is_note(key) and isinstance(entry, dict) and entry.get("value"):
                weights.add(int(entry["value"]))
        return weights


theme = Theme()
