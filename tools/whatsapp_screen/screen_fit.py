"""Put a rendered UI image exactly onto a chroma-green phone screen in a video.

Unlike screen_insert.py, the screen corners are not guessed from a simplified
polygon. Each of the four screen edges is fitted as a straight line to the
contour of the green area, leaving out the rounded corners and anything a
finger covers; the corners are where those lines cross. The UI is warped onto
those corners, so its edges run exactly along the edges of the glass.

Usage:
  python3 screen_fit.py IN.mp4 OUT_noaudio.mp4 PLAN.json [debug_dir]

PLAN.json:
  {"frames": [57, 58, ...],              # source frame numbers, in output order
   "screens": [[0, 20, "typing.png"],    # output frame ranges [a, b) and the UI shown
               [20, 40, "sent.png"]],
   "fade_in": 3}                          # optional: UI fades in over the first N
                                          # output frames of the first range
Output frames that no range covers are copied unchanged.
"""
import json
import sys

import cv2
import numpy as np

src, dst, plan_path = sys.argv[1], sys.argv[2], sys.argv[3]
debug_dir = sys.argv[4] if len(sys.argv) > 4 else None
plan = json.load(open(plan_path))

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

order = plan["frames"]
screens = {p: cv2.imread(p, cv2.IMREAD_COLOR) for _, _, p in plan["screens"]}


def green_amount(img):
    f = img.astype(np.float32)
    b, g, r = f[..., 0], f[..., 1], f[..., 2]
    return np.clip((g - np.maximum(r, b) - 18.0) / 45.0, 0.0, 1.0)


_rng = np.random.default_rng(11)


def fit_edge(pts, p0, p1, corner_cut, band):
    """Fit a line to the contour points that belong to side p0->p1.

    Points within `band` px of the side and away from its ends are candidates;
    RANSAC keeps the longest straight run among them, so a finger crossing the
    edge or a rounded corner does not pull the line.
    """
    d = p1 - p0
    L = np.linalg.norm(d)
    u = d / L
    n = np.array([-u[1], u[0]])
    rel = pts - p0
    s = rel @ u
    dist = np.abs(rel @ n)
    sel = (s > corner_cut) & (s < L - corner_cut) & (dist < band)
    q = pts[sel].astype(np.float64)
    if len(q) < 15:
        return None
    best, best_in = None, None
    for _ in range(300):
        a, b = q[_rng.choice(len(q), 2, replace=False)]
        v = b - a
        nv = np.linalg.norm(v)
        if nv < 0.25 * (L - 2 * corner_cut):
            continue
        v /= nv
        # the edge runs roughly along the side
        if abs(v @ u) < 0.97:
            continue
        nn = np.array([-v[1], v[0]])
        inl = np.abs((q - a) @ nn) < 1.2
        if best_in is None or inl.sum() > best_in.sum():
            best, best_in = (a, v), inl
    if best_in is None or best_in.sum() < 15:
        return None
    vx, vy, x0, y0 = cv2.fitLine(q[best_in].astype(np.float32), cv2.DIST_L2, 0, 0.01, 0.01).ravel()
    return np.array([x0, y0]), np.array([vx, vy]), int(best_in.sum())


def cross(l1, l2):
    (p, d), (q, e) = l1[:2], l2[:2]
    A = np.array([d, -e]).T
    t = np.linalg.solve(A, q - p)
    return p + t[0] * d


def order_corners(quad):
    c = quad.mean(0)
    quad = quad[np.argsort(np.arctan2(quad[:, 1] - c[1], quad[:, 0] - c[0]))]
    el = [np.linalg.norm(quad[(k + 1) % 4] - quad[k]) for k in range(4)]
    short = 0 if el[0] + el[2] < el[1] + el[3] else 1
    top = min([short, short + 2], key=lambda k: (quad[k][1] + quad[(k + 1) % 4][1]) / 2)
    return np.array([quad[(top + m) % 4] for m in range(4)], np.float32)


def fit_screen(img):
    amt = green_amount(img)
    mask = (amt > 0.5).astype(np.uint8)
    n, lab, stats, _ = cv2.connectedComponentsWithStats(mask)
    if n < 2:
        return None, amt
    k = 1 + int(np.argmax(stats[1:, cv2.CC_STAT_AREA]))
    if stats[k, cv2.CC_STAT_AREA] < 0.01 * W * H:
        return None, amt
    comp = (lab == k).astype(np.uint8)
    cnts, _ = cv2.findContours(comp, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)
    cnt = max(cnts, key=cv2.contourArea)
    pts = cnt.reshape(-1, 2).astype(np.float32)
    # first guess: a 4-gon that follows the hull, so each side lies along its
    # edge even in perspective (its corners cut across the rounded corners)
    hull = cv2.convexHull(cnt)
    peri = cv2.arcLength(hull, True)
    box = None
    for eps in np.linspace(0.005, 0.08, 30):
        ap = cv2.approxPolyDP(hull, eps * peri, True)
        if len(ap) == 4:
            box = ap.reshape(4, 2).astype(np.float32)
            break
    if box is None:
        box = cv2.boxPoints(cv2.minAreaRect(hull)).astype(np.float32)
    box = order_corners(box)
    # refine twice: fit lines to the contour near each side, cross them,
    # and use the new corners to select the points again
    for band in (30, 6):
        short = min(np.linalg.norm(box[1] - box[0]), np.linalg.norm(box[3] - box[0]))
        cut = 0.17 * short  # leave out the rounded corners
        lines = [fit_edge(pts, box[i], box[(i + 1) % 4], cut, band) for i in range(4)]
        if any(l is None for l in lines):
            return None, amt
        box = np.array([cross(lines[(i - 1) % 4], lines[i]) for i in range(4)], np.float32)
    return box, amt


fits, amts = {}, {}
for fi in sorted(set(order)):
    q, a = fit_screen(frames[fi])
    fits[fi] = q
    amts[fi] = a

# light temporal smoothing along the output order; a corner that jumps away
# from its neighbours (a finger over an edge) takes their median instead
seq = [fits[fi] for fi in order]
sm = []
for i, q in enumerate(seq):
    win = [seq[j] for j in range(max(0, i - 2), min(len(seq), i + 3)) if seq[j] is not None]
    if not win:
        sm.append(None)
        continue
    med = np.median(np.stack(win), axis=0)
    if q is None or np.abs(q - med).max() > 2.5:
        sm.append(med)
    else:
        w = [seq[j] for j in range(max(0, i - 1), min(len(seq), i + 2)) if seq[j] is not None
             and np.abs(seq[j] - med).max() <= 2.5]
        sm.append(np.mean(np.stack(w), axis=0) if w else q)

# the screen shape in a frame where nothing covers it: used when the screen
# blinks dark for a frame or two, so the UI does not blink with it
lit = [fi for fi in order if fits[fi] is not None]


def screen_for(i):
    for a, b, p in plan["screens"]:
        if a <= i < b:
            return p, i - a, a
    return None, 0, 0


first_a = min(a for a, _, _ in plan["screens"])
fade_in = int(plan.get("fade_in", 0))
out = cv2.VideoWriter(dst, cv2.VideoWriter_fourcc(*"mp4v"), fps, (W, H))
rng = np.random.default_rng(5)
for i, fi in enumerate(order):
    f = frames[fi]
    p, _, a = screen_for(i)
    q = sm[i]
    if p is None or q is None:
        out.write(f)
        continue
    ui = screens[p]
    uh, uw = ui.shape[:2]
    M = cv2.getPerspectiveTransform(np.float32([[0, 0], [uw, 0], [uw, uh], [0, uh]]), q)
    warped = cv2.warpPerspective(ui, M, (W, H), flags=cv2.INTER_AREA)
    warped = cv2.GaussianBlur(warped, (0, 0), 0.5).astype(np.float32)
    alpha = cv2.GaussianBlur(amts[fi], (0, 0), 0.7)[..., None]
    gain = 0.95
    if fade_in and i - first_a < fade_in:
        gain *= (i - first_a + 1) / (fade_in + 1)
    screen_px = warped * gain + rng.normal(0, 2.5, warped.shape).astype(np.float32)
    base = f.astype(np.float32)
    b, g, r = base[..., 0], base[..., 1], base[..., 2]
    np.minimum(g, np.maximum(r, b) * 1.02 + 2.0, out=g)
    comp = base * (1 - alpha) + screen_px * alpha
    out.write(np.clip(comp, 0, 255).astype(np.uint8))
    if debug_dir and i % 6 == 0:
        dbg = f.copy()
        cv2.polylines(dbg, [np.round(q).astype(np.int32)], True, (0, 0, 255), 1, cv2.LINE_AA)
        cv2.imwrite(f"{debug_dir}/fit_{i:03d}.png", dbg)
        cv2.imwrite(f"{debug_dir}/comp_{i:03d}.png", np.clip(comp, 0, 255).astype(np.uint8))
out.release()
print("out frames", len(order), "fitted", sum(fits[fi] is not None for fi in order))
