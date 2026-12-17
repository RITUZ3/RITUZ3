"""Replace a chroma-green phone screen in a video with rendered UI images.

Usage: python3 screen_insert.py IN.mp4 OUT_noaudio.mp4 SCHEDULE.json [debug_dir]
SCHEDULE.json: [[t_start, t_end, "screen.png"], ...] in seconds.
Frames outside every range are copied unchanged.
"""
import json
import sys

import cv2
import numpy as np

src, dst, sched_path = sys.argv[1], sys.argv[2], sys.argv[3]
debug_dir = sys.argv[4] if len(sys.argv) > 4 else None
schedule = json.load(open(sched_path))
screens = {p: cv2.imread(p, cv2.IMREAD_COLOR) for _, _, p in schedule}

cap = cv2.VideoCapture(src)
fps = cap.get(cv2.CAP_PROP_FPS)
frames = []
while True:
    ok, f = cap.read()
    if not ok:
        break
    frames.append(f)
cap.release()
H, W = frames[0].shape[:2]


def green_amount(img):
    """0..1 per pixel: how much the pixel is screen green rather than anything else."""
    f = img.astype(np.float32)
    b, g, r = f[..., 0], f[..., 1], f[..., 2]
    excess = g - np.maximum(r, b)
    return np.clip((excess - 18.0) / 45.0, 0.0, 1.0), g


def screen_quad(img):
    amt, g = green_amount(img)
    mask = (amt > 0.5).astype(np.uint8) * 255
    mask = cv2.morphologyEx(mask, cv2.MORPH_CLOSE, np.ones((9, 9), np.uint8))
    mask = cv2.morphologyEx(mask, cv2.MORPH_OPEN, np.ones((5, 5), np.uint8))
    n, lab, stats, _ = cv2.connectedComponentsWithStats(mask)
    if n < 2:
        return None, 0.0
    k = 1 + int(np.argmax(stats[1:, cv2.CC_STAT_AREA]))
    if stats[k, cv2.CC_STAT_AREA] < 0.01 * W * H:
        return None, 0.0
    comp = (lab == k).astype(np.uint8)
    cnts, _ = cv2.findContours(comp, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)
    hull = cv2.convexHull(max(cnts, key=cv2.contourArea))
    quad = None
    peri = cv2.arcLength(hull, True)
    for eps in np.linspace(0.01, 0.08, 15):
        ap = cv2.approxPolyDP(hull, eps * peri, True)
        if len(ap) == 4:
            quad = ap.reshape(4, 2).astype(np.float32)
            break
    if quad is None:
        quad = cv2.boxPoints(cv2.minAreaRect(hull)).astype(np.float32)
    # order TL, TR, BR, BL for a phone at any tilt: sort clockwise, the top is the
    # short edge that sits higher in the frame
    c = quad.mean(0)
    quad = quad[np.argsort(np.arctan2(quad[:, 1] - c[1], quad[:, 0] - c[0]))]
    el = [np.linalg.norm(quad[(k + 1) % 4] - quad[k]) for k in range(4)]
    short = 0 if el[0] + el[2] < el[1] + el[3] else 1
    cand = [short, short + 2]
    top = min(cand, key=lambda k: (quad[k][1] + quad[(k + 1) % 4][1]) / 2)
    quad = np.array([quad[(top + m) % 4] for m in range(4)], np.float32)
    # brightness of the lit screen, to fade the UI in and out with it
    level = float(np.median(g[comp > 0])) if comp.any() else 0.0
    return quad, level


def screen_for(t):
    for a, b, p in schedule:
        if a <= t < b:
            return p
    return None


quads, levels = [], []
for f in frames:
    q, lv = screen_quad(f)
    quads.append(q)
    levels.append(lv)

# A finger over a corner shrinks the fitted screen: replace such frames with the
# last good one. Never carry a quad across a jump (a hard cut).
def area(q):
    return cv2.contourArea(q.astype(np.float32))

good = [None] * len(quads)
last = None
for i, q in enumerate(quads):
    if q is None:
        last = None
        continue
    if last is not None and np.abs(q - last).max() < 40 and area(q) < 0.95 * area(last):
        good[i] = last
    else:
        good[i] = q
        last = q
quads = good

sm = [None] * len(quads)
for i, q in enumerate(quads):
    if q is None:
        continue
    win = []
    for j in range(max(0, i - 2), min(len(quads), i + 3)):
        if quads[j] is not None and np.abs(quads[j] - q).max() < 25:
            win.append(quads[j])
    sm[i] = np.median(np.stack(win), axis=0)

ref_level = max(levels) if max(levels) > 0 else 1.0
fourcc = cv2.VideoWriter_fourcc(*"mp4v")
out = cv2.VideoWriter(dst, fourcc, fps, (W, H))
rng = np.random.default_rng(3)

for i, f in enumerate(frames):
    t = i / fps
    p = screen_for(t)
    q = sm[i]
    if p is None or q is None:
        out.write(f)
        continue
    ui = screens[p]
    uh, uw = ui.shape[:2]
    # grow the quad a little so the UI reaches the rounded screen edges
    c = q.mean(0)
    qq = c + (q - c) * 1.012
    M = cv2.getPerspectiveTransform(np.float32([[0, 0], [uw, 0], [uw, uh], [0, uh]]), qq)
    warped = cv2.warpPerspective(ui, M, (W, H), flags=cv2.INTER_AREA, borderMode=cv2.BORDER_CONSTANT)
    warped = cv2.GaussianBlur(warped, (0, 0), 0.6)

    amt, _ = green_amount(f)
    alpha = cv2.GaussianBlur(amt, (0, 0), 0.8)[..., None]
    gain = np.clip(levels[i] / ref_level, 0.0, 1.0) * 0.92
    screen_px = warped.astype(np.float32) * gain
    # film grain on the inserted screen so it sits in the footage
    screen_px += rng.normal(0, 3.0, screen_px.shape).astype(np.float32)

    base = f.astype(np.float32)
    # despill green light on hands and coat near the screen
    # the lit green screen spills on everything around it; nothing else in the
    # scene is pure green, so despill the whole frame
    b, g, r = base[..., 0], base[..., 1], base[..., 2]
    np.minimum(g, np.maximum(r, b) * 1.02 + 2.0, out=g)

    comp = base * (1 - alpha) + screen_px * alpha
    out.write(np.clip(comp, 0, 255).astype(np.uint8))
    if debug_dir and i % 12 == 0:
        dbg = f.copy()
        cv2.polylines(dbg, [q.astype(np.int32)], True, (0, 0, 255), 2)
        cv2.imwrite(f"{debug_dir}/quad_{i:03d}.jpg", dbg)

out.release()
print("frames", len(frames), "fps", fps, "quads found", sum(x is not None for x in quads))
