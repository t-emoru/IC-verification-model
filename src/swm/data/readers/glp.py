"""
Tolerant reader for .glp layout files.

Spec: TECHNICAL_IMPLEMENTATION.md B.3 | Stage: 0 | Evidence: [L1, L2]

STATUS: [VERIFY]
----------------
The exact .glp grammar used by LithoBench is NOT asserted here. This parser
recognises the rectangle/polygon constructs that appear in this family of layout
formats and, crucially, REPORTS what it could not interpret instead of silently
dropping it. `parse()` returns both the geometry it recovered and the token
histogram of everything it saw, so the inventory can show you the real grammar
and this module can then be tightened against it.

That is deliberate. A layout parser that quietly discards the constructs it does
not understand produces a picture that looks plausible and is missing shapes -
the same failure mode the project flags for physically-plausible-but-wrong
fields, applied to geometry.

Authoritative parsing for anything that feeds a metric must go through the
pinned LithoBench implementation, not this module. This is preview tooling.
"""

from __future__ import annotations

import re
from dataclasses import dataclass, field
from pathlib import Path

import numpy as np

# Constructs of the form:  RECT <layer?> <x> <y> <w> <h> ;
_RECT = re.compile(r"^\s*(RECT|BOX)\b(.*?);?\s*$", re.IGNORECASE)
# Constructs of the form:  PGON/POLYGON <layer?> x1 y1 x2 y2 ... ;
_PGON = re.compile(r"^\s*(PGON|POLYGON|PATH)\b(.*?);?\s*$", re.IGNORECASE)
_NUM = re.compile(r"-?\d+(?:\.\d+)?")


@dataclass
class GlpLayout:
    """Geometry recovered from a .glp file, plus what was not understood."""

    path: Path
    rects: list[tuple[float, float, float, float]] = field(default_factory=list)
    polygons: list[np.ndarray] = field(default_factory=list)
    header_lines: list[str] = field(default_factory=list)
    token_counts: dict[str, int] = field(default_factory=dict)
    unparsed: list[str] = field(default_factory=list)
    n_lines: int = 0

    @property
    def n_shapes(self) -> int:
        return len(self.rects) + len(self.polygons)

    def bounds(self) -> tuple[float, float, float, float] | None:
        """(xmin, ymin, xmax, ymax) over all recovered geometry."""
        xs: list[float] = []
        ys: list[float] = []
        for x, y, w, h in self.rects:
            xs += [x, x + w]
            ys += [y, y + h]
        for poly in self.polygons:
            if poly.size:
                xs += [float(poly[:, 0].min()), float(poly[:, 0].max())]
                ys += [float(poly[:, 1].min()), float(poly[:, 1].max())]
        if not xs:
            return None
        return min(xs), min(ys), max(xs), max(ys)

    def summary(self) -> str:
        b = self.bounds()
        extent = f"bbox=({b[0]:.0f},{b[1]:.0f})-({b[2]:.0f},{b[3]:.0f})" if b else "bbox=n/a"
        return (
            f"{self.path.name}: {len(self.rects)} rect, {len(self.polygons)} poly, "
            f"{extent}, {len(self.unparsed)} unparsed line(s) of {self.n_lines}"
        )


def parse(path: str | Path, max_lines: int = 200_000) -> GlpLayout:
    """Parse a .glp file, recovering what it can and recording what it cannot."""
    path = Path(path)
    out = GlpLayout(path=path)

    with path.open("r", errors="replace") as fh:
        for i, line in enumerate(fh):
            if i >= max_lines:
                out.unparsed.append(f"<truncated after {max_lines} lines>")
                break
            out.n_lines = i + 1
            stripped = line.strip()
            if not stripped:
                continue
            if i < 12:
                out.header_lines.append(stripped)

            # Strip C-style comments: the BEGIN line carries a
            # `/* GL1TOGULP CALLED ON ... */` banner in the benchmark files.
            stripped = re.sub(r"/\*.*?\*/", " ", stripped).strip()
            if not stripped:
                continue

            token = stripped.split()[0].upper()
            out.token_counts[token] = out.token_counts.get(token, 0) + 1

            m = _RECT.match(stripped)
            if m:
                nums = [float(n) for n in _NUM.findall(m.group(2))]
                # Trailing 4 numbers are taken as the geometry; any leading value
                # is a layer/level identifier.
                if len(nums) >= 4:
                    out.rects.append(tuple(nums[-4:]))  # type: ignore[arg-type]
                else:
                    out.unparsed.append(stripped)
                continue

            m = _PGON.match(stripped)
            if m:
                nums = [float(n) for n in _NUM.findall(m.group(2))]
                # An odd count means a leading layer/level id precedes the
                # coordinate pairs; drop it rather than discarding the shape.
                if len(nums) % 2 == 1:
                    nums = nums[1:]
                if len(nums) >= 6:
                    out.polygons.append(np.asarray(nums, dtype=float).reshape(-1, 2))
                else:
                    out.unparsed.append(stripped)
                continue

            # Structural keywords carry no geometry and are not failures.
            # Structural keywords carry no geometry and are not failures.
            # EQUV is a real variant: lithodata/*/glp writes `EQUV` where
            # lithobench_benchmark writes `EQUIV`. Both appear in this corpus.
            if token in {
                "BEGIN", "END", "EQUIV", "EQUV", "CNAME", "LEVEL", "CELL",
                "ENDCELL", "HEADER", "UNITS", "PRIME", "#", "//", "/*",
            }:
                continue
            out.unparsed.append(stripped)

    return out


def rasterize(layout: GlpLayout, size: int = 512, pad: float = 0.02) -> np.ndarray | None:
    """
    Render recovered geometry to a binary array for preview only.

    Rectangles are filled exactly; polygons are filled by even-odd scanline test.
    Returns None when no geometry was recovered, so callers can fall back to
    showing the raw text rather than displaying a blank image as if it were data.
    """
    b = layout.bounds()
    if b is None:
        return None
    xmin, ymin, xmax, ymax = b
    w = max(xmax - xmin, 1e-9)
    h = max(ymax - ymin, 1e-9)
    span = max(w, h) * (1 + 2 * pad)
    cx, cy = (xmin + xmax) / 2, (ymin + ymax) / 2
    x0, y0 = cx - span / 2, cy - span / 2

    img = np.zeros((size, size), dtype=np.float32)
    scale = size / span

    for x, y, rw, rh in layout.rects:
        c0 = int(round((x - x0) * scale))
        r0 = int(round((y - y0) * scale))
        c1 = int(round((x + rw - x0) * scale))
        r1 = int(round((y + rh - y0) * scale))
        c0, c1 = sorted((max(0, c0), min(size, c1)))
        r0, r1 = sorted((max(0, r0), min(size, r1)))
        img[r0:r1, c0:c1] = 1.0

    if layout.polygons:
        yy = (np.arange(size) + 0.5) / scale + y0
        xx = (np.arange(size) + 0.5) / scale + x0
        for poly in layout.polygons:
            img = np.maximum(img, _fill_polygon(poly, xx, yy))

    return img


def _fill_polygon(poly: np.ndarray, xx: np.ndarray, yy: np.ndarray) -> np.ndarray:
    """Even-odd scanline fill of one polygon onto the (yy, xx) grid."""
    n = len(poly)
    out = np.zeros((yy.size, xx.size), dtype=np.float32)
    for r, y in enumerate(yy):
        xs: list[float] = []
        for i in range(n):
            x1, y1 = poly[i]
            x2, y2 = poly[(i + 1) % n]
            if (y1 <= y < y2) or (y2 <= y < y1):
                t = (y - y1) / (y2 - y1)
                xs.append(x1 + t * (x2 - x1))
        if not xs:
            continue
        xs.sort()
        for a, b in zip(xs[0::2], xs[1::2]):
            out[r, (xx >= a) & (xx <= b)] = 1.0
    return out
