#!/usr/bin/env python3
"""Validate mathematical and visual consistency of Shortsy Safe-Zone Pack v1.2.0.

Checks:
1. safe-zones.json geometry (organic + ad presets, pixel <-> percent parity,
   universal intersection invariant across Shorts/Reels/TikTok).
2. Every referenced SVG exists, parses cleanly as XML with 1080x1920 viewBox,
   and contains exact matching safe-box <rect> coordinates.
3. Every referenced PNG exists, is 1080x1920 8-bit RGBA, has transparent
   safe-box interior (alpha == 0), and translucent exclusion edges (alpha > 0).
"""
from __future__ import annotations

import json
import struct
import sys
import xml.etree.ElementTree as ET
import zlib
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
W, H = 1080, 1920


def _decode_png_rgba(path: Path) -> tuple[int, int, bytes]:
    raw = path.read_bytes()
    if raw[:8] != b"\x89PNG\r\n\x1a\n":
        raise ValueError(f"{path.name}: invalid PNG signature")
    pos = 8
    width = height = bit_depth = color_type = 0
    idat_chunks = []
    while pos < len(raw):
        length = struct.unpack(">I", raw[pos : pos + 4])[0]
        ctype = raw[pos + 4 : pos + 8]
        cdata = raw[pos + 8 : pos + 8 + length]
        pos += 12 + length
        if ctype == b"IHDR":
            width, height, bit_depth, color_type, *_ = struct.unpack(">IIBBBBB", cdata)
        elif ctype == b"IDAT":
            idat_chunks.append(cdata)
        elif ctype == b"IEND":
            break
    if (width, height) != (W, H) or bit_depth != 8 or color_type != 6:
        raise ValueError(
            f"{path.name}: expected {W}x{H} 8-bit RGBA (6), got {width}x{height} depth={bit_depth} type={color_type}"
        )
    decompressed = zlib.decompress(b"".join(idat_chunks))
    stride = width * 4
    out = bytearray(height * stride)
    idx = 0
    for y in range(height):
        flt = decompressed[idx]
        idx += 1
        row_start = y * stride
        prev_start = (y - 1) * stride
        for x in range(stride):
            val = decompressed[idx + x]
            a = out[row_start + x - 4] if x >= 4 else 0
            b = out[prev_start + x] if y > 0 else 0
            c = out[prev_start + x - 4] if (y > 0 and x >= 4) else 0
            if flt == 0:
                recon = val
            elif flt == 1:
                recon = (val + a) & 0xFF
            elif flt == 2:
                recon = (val + b) & 0xFF
            elif flt == 3:
                recon = (val + ((a + b) // 2)) & 0xFF
            elif flt == 4:
                p = a + b - c
                pa, pb, pc = abs(p - a), abs(p - b), abs(p - c)
                pr = a if (pa <= pb and pa <= pc) else (b if pb <= pc else c)
                recon = (val + pr) & 0xFF
            else:
                raise ValueError(f"{path.name}: unsupported PNG filter {flt}")
            out[row_start + x] = recon
        idx += stride
    return width, height, bytes(out)


def _alpha_at(rgba: bytes, x: int, y: int) -> int:
    return rgba[(y * W + x) * 4 + 3]


def _check_box_geometry(name: str, obj: dict) -> None:
    ex = obj["exclusions_px"]
    ep = obj["exclusions_pct"]
    sb = obj["safe_box_px"]
    sp = obj["safe_box_pct"]

    assert sb["x"] == ex["left"], f"{name}: x != left"
    assert sb["y"] == ex["top"], f"{name}: y != top"
    assert sb["x2"] == W - ex["right"], f"{name}: x2 != 1080 - right"
    assert sb["y2"] == H - ex["bottom"], f"{name}: y2 != 1920 - bottom"
    assert sb["width"] == sb["x2"] - sb["x"], f"{name}: width mismatch"
    assert sb["height"] == sb["y2"] - sb["y"], f"{name}: height mismatch"

    assert abs(ep["top"] - round(ex["top"] / H * 100, 2)) <= 0.01, f"{name}: top pct"
    assert abs(ep["bottom"] - round(ex["bottom"] / H * 100, 2)) <= 0.01, f"{name}: bottom pct"
    assert abs(ep["left"] - round(ex["left"] / W * 100, 2)) <= 0.01, f"{name}: left pct"
    assert abs(ep["right"] - round(ex["right"] / W * 100, 2)) <= 0.01, f"{name}: right pct"
    assert abs(sp["width"] - round(sb["width"] / W * 100, 2)) <= 0.01, f"{name}: width pct"
    assert abs(sp["height"] - round(sb["height"] / H * 100, 2)) <= 0.01, f"{name}: height pct"


def _check_svg_and_png(label: str, sb: dict, files: dict, version: str) -> None:
    svg_path = ROOT / files["svg"]
    png_path = ROOT / files["png"]
    assert svg_path.exists(), f"Missing SVG: {svg_path}"
    assert png_path.exists(), f"Missing PNG: {png_path}"

    tree = ET.parse(svg_path)
    root = tree.getroot()
    assert root.attrib.get("width") == str(W), f"{svg_path.name}: width"
    assert root.attrib.get("height") == str(H), f"{svg_path.name}: height"
    assert root.attrib.get("viewBox") == f"0 0 {W} {H}", f"{svg_path.name}: viewBox"
    svg_text = svg_path.read_text(encoding="utf-8")
    assert f"v{version}" in svg_text, f"{svg_path.name}: missing v{version} tag"

    rects = root.findall(".//{http://www.w3.org/2000/svg}rect")
    safe_match = any(
        int(float(r.attrib.get("x", -1))) == sb["x"]
        and int(float(r.attrib.get("y", -1))) == sb["y"]
        and int(float(r.attrib.get("width", -1))) == sb["width"]
        and int(float(r.attrib.get("height", -1))) == sb["height"]
        for r in rects
    )
    assert safe_match, f"{svg_path.name}: safe_box rect {sb} not found"

    _, _, rgba = _decode_png_rgba(png_path)
    # Sample clear center-safe pixel (avoiding crosshair at center)
    cx = sb["x"] + sb["width"] // 2 + 120
    cy = sb["y"] + sb["height"] // 2 + 120
    assert _alpha_at(rgba, cx, cy) == 0, f"{png_path.name}: safe interior not transparent at ({cx},{cy})"
    assert _alpha_at(rgba, 540, 20) > 0, f"{png_path.name}: top exclusion not shaded"
    assert _alpha_at(rgba, 540, 1900) > 0, f"{png_path.name}: bottom exclusion not shaded"
    assert _alpha_at(rgba, 1060, 700) > 0, f"{png_path.name}: right exclusion not shaded"


def main() -> int:
    spec = json.loads((ROOT / "safe-zones.json").read_text(encoding="utf-8"))
    version = spec["version"]
    platforms = spec["platforms"]

    # Check universal intersection across Shorts, Reels, TikTok for both organic and ad
    for variant in ("organic", "ad"):
        indiv = [platforms[k]["presets"][variant]["safe_box_px"] for k in ("youtube-shorts", "instagram-reels", "tiktok")]
        expected_x = max(b["x"] for b in indiv)
        expected_y = max(b["y"] for b in indiv)
        expected_x2 = min(b["x2"] for b in indiv)
        expected_y2 = min(b["y2"] for b in indiv)
        univ_sb = platforms["cross-platform-universal"]["presets"][variant]["safe_box_px"]
        assert (univ_sb["x"], univ_sb["y"], univ_sb["x2"], univ_sb["y2"]) == (
            expected_x,
            expected_y,
            expected_x2,
            expected_y2,
        ), f"Universal {variant} intersection mismatch"

    checked_assets = 0
    for key, pdata in platforms.items():
        _check_box_geometry(f"{key}[root]", pdata)
        org = pdata["presets"]["organic"]
        ad = pdata["presets"]["ad"]
        _check_box_geometry(f"{key}[organic]", org)
        _check_box_geometry(f"{key}[ad]", ad)
        assert ad["exclusions_px"]["bottom"] == org["exclusions_px"]["bottom"] + 86, f"{key}: ad extra bottom != +86 px"
        assert ad["safe_box_px"]["height"] == org["safe_box_px"]["height"] - 86, f"{key}: ad height != organic - 86 px"
        _check_svg_and_png(f"{key}[organic]", org["safe_box_px"], org["files"], version)
        _check_svg_and_png(f"{key}[ad]", ad["safe_box_px"], ad["files"], version)
        checked_assets += 2

    print(
        f"PASS: Shortsy Safe-Zone Spec v{version} verified ({len(platforms)} platforms x 2 presets = {checked_assets} SVG/PNG pairs)."
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
