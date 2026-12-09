#!/usr/bin/env python3
"""Generates Ultima's default wallpaper (light and dark) as smooth colour fields.

Usage: python3 tools/make-wallpaper.py
Writes into system_files/usr/share/wallpapers/Ultima/contents/.
"""
import math
from pathlib import Path

import numpy as np
from PIL import Image

W, H = 3840, 2160
OUT = Path(__file__).resolve().parent.parent / "system_files/usr/share/wallpapers/Ultima/contents"

# (x, y, radius, rgb) of soft light sources, in 0..1 screen units
LIGHT = dict(base=(232, 238, 252), blobs=[
    (0.05, 0.10, 1.00, (110, 150, 255)),
    (1.00, 0.25, 0.95, (185, 140, 255)),
    (0.55, 1.10, 0.90, (110, 215, 235)),
    (0.45, 0.45, 0.55, (245, 246, 255)),
])
DARK = dict(base=(14, 18, 36), blobs=[
    (0.05, 0.10, 1.00, (35, 70, 190)),
    (1.00, 0.25, 0.95, (100, 45, 175)),
    (0.55, 1.10, 0.90, (15, 115, 145)),
    (0.45, 0.45, 0.55, (14, 18, 40)),
])


def render(spec):
    ys, xs = np.mgrid[0:H, 0:W].astype(np.float32)
    xs /= W
    ys /= H
    img = np.zeros((H, W, 3), np.float32) + np.array(spec["base"], np.float32)
    for bx, by, r, rgb in spec["blobs"]:
        d = np.sqrt(((xs - bx) * (W / H)) ** 2 + (ys - by) ** 2)
        a = np.exp(-((d / r) ** 2) * 1.6) * 0.9
        img = img * (1 - a[..., None]) + np.array(rgb, np.float32) * a[..., None]
    # a little noise prevents colour banding on 8-bit screens
    img += np.random.default_rng(7).normal(0, 1.2, img.shape)
    return Image.fromarray(np.clip(img, 0, 255).astype(np.uint8))


for name, spec in (("images", LIGHT), ("images_dark", DARK)):
    d = OUT / name
    d.mkdir(parents=True, exist_ok=True)
    render(spec).save(d / f"{W}x{H}.jpg", quality=92, optimize=True)
    print("wrote", d / f"{W}x{H}.jpg")
