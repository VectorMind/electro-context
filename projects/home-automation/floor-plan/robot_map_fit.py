"""Fit the Home 3D model's room outlines to a robot vacuum map screenshot.

Run with: uv run --with numpy --with scipy --with pillow python robot_map_fit.py MODEL_GLTF SCREENSHOT OUT_PNG

Prints the fitted transform, the map cell size, and the wall-to-wall spans in
MEASURES, then writes the robot map turned to the viewer's orientation with the
fitted model walls and the measured spans drawn on it.
"""
import base64
import json
import math
import struct
import sys
from collections import Counter

import numpy as np
from PIL import Image, ImageDraw, ImageFont
from scipy import ndimage, optimize

CELL_M = 0.05  # Valetudo / Roborock occupancy grid cell
FLAT_BOTTOM_PX = 528  # rows below this are reflections through the front door
CROP = (40, 135, 745, 535)  # flat area of the 2021-03-07 screenshot

# Wall-to-wall spans read from the 2021-03-07 screenshot, in screen pixels:
# (label, axis, fixed coordinate, start face, end face, model span m)
MEASURES = [
    ("Office", "u", 320, 55, 252, 3.60),
    ("Corridor", "u", 290, 271, 321, 1.00),
    ("WC/bath block", "u", 330, 322, 443, 1.96),
    ("Living", "u", 320, 445, 727, 5.30),
    ("Bedroom", "u", 485, 55, 252, 3.60),
    ("Hallway", "u", 500, 271, 521, 4.47),
    ("Kitchen", "u", 485, 522, 727, 3.61),
    ("Interior width", "u", 525, 55, 727, 12.11),
    ("Office", "v", 110, 151, 368, 3.85),
    ("Bedroom", "v", 110, 373, 515, 2.85),
    ("Corridor", "v", 285, 276, 400, 2.28),
    ("Hallway", "v", 420, 406, 520, 2.23),
    ("Living", "v", 500, 151, 390, 4.48),
    ("Kitchen", "v", 690, 393, 520, 2.23),
]


def load_gltf(path):
    g = json.load(open(path))
    buf = base64.b64decode(g["buffers"][0]["uri"].split(",", 1)[1])

    def accessor(i):
        a = g["accessors"][i]
        bv = g["bufferViews"][a["bufferView"]]
        off = bv.get("byteOffset", 0) + a.get("byteOffset", 0)
        n = {"SCALAR": 1, "VEC2": 2, "VEC3": 3, "VEC4": 4}[a["type"]]
        fmt = {5126: "f", 5123: "H", 5125: "I", 5121: "B"}[a["componentType"]]
        stride = bv.get("byteStride", struct.calcsize(fmt) * n)
        return [struct.unpack_from("<" + fmt * n, buf, off + k * stride) for k in range(a["count"])]

    parent = {c: i for i, n in enumerate(g["nodes"]) for c in n.get("children", [])}

    def qrot(q, v):
        x, y, z, w = q
        cx, cy, cz = y * v[2] - z * v[1], z * v[0] - x * v[2], x * v[1] - y * v[0]
        dx, dy, dz = y * cz - z * cy, z * cx - x * cz, x * cy - y * cx
        return (v[0] + 2 * w * cx + 2 * dx, v[1] + 2 * w * cy + 2 * dy, v[2] + 2 * w * cz + 2 * dz)

    def to_world(i, p):
        while i is not None:
            n = g["nodes"][i]
            s = n.get("scale", [1, 1, 1])
            p = (p[0] * s[0], p[1] * s[1], p[2] * s[2])
            if "rotation" in n:
                p = qrot(n["rotation"], p)
            t = n.get("translation", [0, 0, 0])
            p = (p[0] + t[0], p[1] + t[1], p[2] + t[2])
            i = parent.get(i)
        return p

    meshes = {}
    for i, n in enumerate(g["nodes"]):
        if "mesh" not in n:
            continue
        tris = []
        for pr in g["meshes"][n["mesh"]]["primitives"]:
            pts = [to_world(i, p) for p in accessor(pr["attributes"]["POSITION"])]
            idx = [k[0] for k in accessor(pr["indices"])]
            tris += [[pts[j] for j in idx[k:k + 3]] for k in range(0, len(idx), 3)]
        meshes[n["name"]] = tris
    return meshes


def wall_slice(tris, h=1.0):
    """Plan-view (x, z) segments where the wall mesh crosses height h."""
    segs = []
    for t in tris:
        pts = []
        for a, b in ((0, 1), (1, 2), (2, 0)):
            A, B = t[a], t[b]
            if (A[1] - h) * (B[1] - h) < 0:
                s = (h - A[1]) / (B[1] - A[1])
                pts.append((A[0] + s * (B[0] - A[0]), A[2] + s * (B[2] - A[2])))
        if len(pts) == 2:
            segs.append(pts)
    return segs


def floor_edges(meshes):
    """Outline segments of every indoor floor mesh: the rooms' inner wall faces."""
    edges = []
    for name, tris in meshes.items():
        if not name.endswith("floor") or name.startswith("Balcony"):
            continue
        cnt = Counter()
        for t in tris:
            if not all(abs(v[1]) < 0.05 for v in t):
                continue
            for a, b in ((0, 1), (1, 2), (2, 0)):
                A = (round(t[a][0], 3), round(t[a][2], 3))
                B = (round(t[b][0], 3), round(t[b][2], 3))
                cnt[tuple(sorted((A, B)))] += 1
        edges += [k for k, v in cnt.items() if v == 1]
    return edges


def cell_size_px(rgb):
    """Screen pixels per map cell, from the periodicity of colour edges."""
    a = rgb[CROP[1]:FLAT_BOTTOM_PX, CROP[0]:CROP[2]].astype(int)
    best = []
    for axis in (1, 0):
        prof = (np.abs(np.diff(a, axis=axis)).sum(2) > 60).sum(axis=0 if axis == 1 else 1)
        n = np.arange(len(prof))
        scores = [(abs(np.sum(prof * np.exp(2j * np.pi * n / p))), p) for p in np.arange(2.0, 4.0, 0.005)]
        best.append(max(scores)[1])
    return best


def main(model_path, shot_path, out_path):
    meshes = load_gltf(model_path)
    rgb = np.asarray(Image.open(shot_path).convert("RGB"))
    dark = rgb.max(2) < 90
    lab, n = ndimage.label(dark)
    sizes = ndimage.sum(dark, lab, range(1, n + 1))
    walls = np.isin(lab, np.where(sizes >= 6)[0] + 1)

    # model room outlines rasterised at 1 cm, as a distance field in metres
    x0, z0, res = -6.8, -4.0, 0.01
    m = np.zeros((800, 1300), bool)
    for a, b in floor_edges(meshes):
        k = max(2, int(math.dist(a, b) / 0.005))
        for i in range(k + 1):
            m[int((a[1] + (b[1] - a[1]) * i / k - z0) / res), int((a[0] + (b[0] - a[0]) * i / k - x0) / res)] = True
    dist = ndimage.distance_transform_edt(~m) * res

    vy, ux = np.nonzero(walls)
    keep = vy < FLAT_BOTTOM_PX
    U, V = ux[keep].astype(float), vy[keep].astype(float)

    def to_model(p):
        sx, sy, th, tx, ty = p
        c, s = math.cos(th), math.sin(th)
        a, b = (U - tx) / sx, (V - ty) / sy
        return c * a + s * b, -s * a + c * b

    def cost(p, trunc):
        x, z = to_model(p)
        d = ndimage.map_coordinates(dist, [(z - z0) / res, (x - x0) / res], order=1, mode="constant", cval=1.0)
        return np.mean(np.minimum(d, trunc) ** 2)

    grid = [(s, s, math.pi, tx, ty) for s in np.arange(50, 62, 0.5)
            for tx in np.arange(360, 420, 4) for ty in np.arange(320, 370, 4)]
    p = np.array(min(grid, key=lambda q: cost(q, 0.25)))
    for trunc in (0.25, 0.15, 0.10):
        p = optimize.minimize(lambda q: cost(q, trunc), p, method="Nelder-Mead",
                              options={"maxiter": 6000, "xatol": 1e-4, "fatol": 1e-7}).x
    sx, sy, th, tx, ty = p
    cells = cell_size_px(rgb)
    real = np.mean(cells) / CELL_M
    print(f"fit: {sx:.2f} x {sy:.2f} px per model metre, rotation {math.degrees(th) - 180:+.2f} deg")
    print(f"map cell {cells[0]:.3f} x {cells[1]:.3f} px -> {real:.1f} px per real metre")
    print(f"model metre = {sx / real:.3f} (x) and {sy / real:.3f} (z) real metres")
    for label, axis, _, a, b, model in MEASURES:
        span = (b - a - 1) / real
        print(f"  {label:15s} {'x' if axis == 'u' else 'z'}  robot {span:5.2f} m  model {model:5.2f} m  diff {span - model:+.2f}")

    # figure: crop, turn 180 deg to the viewer's orientation, enlarge
    k = 1.5
    X1, Y1 = CROP[2], CROP[3]
    img = Image.open(shot_path).convert("RGB").crop(CROP).rotate(180)
    img = img.point(lambda v: int(v * 0.6 + 100))
    img = img.resize((int(img.width * k), int(img.height * k)), Image.NEAREST)
    d = ImageDraw.Draw(img, "RGBA")
    R = lambda u, v: ((X1 - u) * k, (Y1 - v) * k)
    c, s = math.cos(th), math.sin(th)
    M = lambda x, z: R(tx + sx * (c * x - s * z), ty + sy * (s * x + c * z))
    for a, b in wall_slice(meshes["Rooms"]):
        d.line([M(*a), M(*b)], fill=(200, 30, 60, 230), width=3)
    try:
        font = ImageFont.truetype("segoeui.ttf", 15)
    except OSError:
        font = ImageFont.load_default()
    for label, axis, fixed, a, b, model in MEASURES:
        span = (b - a - 1) / real
        if axis == "u":
            p0, p1 = R(a, fixed), R(b, fixed)
        else:
            p0, p1 = R(fixed, a), R(fixed, b)
        d.line([p0, p1], fill=(20, 50, 120, 255), width=2)
        for q in (p0, p1):
            d.ellipse([q[0] - 3, q[1] - 3, q[0] + 3, q[1] + 3], fill=(20, 50, 120, 255))
        mid = ((p0[0] + p1[0]) / 2, (p0[1] + p1[1]) / 2)
        text = f"{span:.2f} ({model:.2f})"
        w = d.textlength(text, font=font)
        box = [mid[0] - w / 2 - 3, mid[1] - 10, mid[0] + w / 2 + 3, mid[1] + 10]
        d.rectangle(box, fill=(255, 255, 255, 230))
        d.text((mid[0] - w / 2, mid[1] - 9), text, fill=(20, 50, 120, 255), font=font)
    img.save(out_path)


if __name__ == "__main__":
    main(*sys.argv[1:4])
