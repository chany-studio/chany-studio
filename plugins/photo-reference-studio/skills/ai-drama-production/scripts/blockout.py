#!/usr/bin/env python3
"""평면도 좌표로 카메라에서 본 방의 원근을 단순한 색 덩어리로 그린다(생성 없음).

쓰는 법: python3 blockout.py 콘티.json 카메라이름 출력.png [--lens 40] [--height 1.5] [--pitch -3] [--people]
콘티 JSON에 "room"(walls, openings, blocks, rugs)이 있어야 한다. 좌표는 미터, 위가 북쪽.
그림·영상 생성에 '원근과 물건 자리만' 참조로 넣는다. 색과 재질은 넣지 않는다고 적는다.
렌즈는 --lens로 준 값(기본 40mm)이라 previz.py가 컷 크기로 계산한 렌즈와 조금 다를 수 있다.
나가는 값: 0 저장함, 2 실행 실패(인자가 모자라거나 카메라 이름·room이 없음). Pillow가 필요하다.
"""
import json
import math
import sys


def aspect(d):
    """화면비. 콘티 JSON의 "aspect"("16:9" 기본, "9:16" 세로). 센서 긴 변 36mm 기준.
    돌려주는 값: (가로 픽셀, 세로 픽셀), 화면 세로에 해당하는 센서 mm, 화면 가로에 해당하는 센서 mm"""
    w, h = (int(x) for x in str(d.get("aspect", "16:9")).split(":"))
    if w <= 0 or h <= 0: raise ValueError("aspect는 16:9처럼 0보다 큰 두 수여야 한다")
    if w >= h: sv, sw, res = 36 * h / w, 36.0, (1280, round(1280 * h / w))
    else: sv, sw, res = 36.0, 36 * w / h, (round(1280 * w / h), 1280)
    return res, sv, sw



def arg(name, default):
    if name not in sys.argv: return default
    try: return float(sys.argv[sys.argv.index(name) + 1])
    except (IndexError, ValueError): print("%s 뒤에 숫자가 없다" % name, file=sys.stderr); sys.exit(2)


def main():
    if len(sys.argv) < 4: print(__doc__); sys.exit(2)
    try: from PIL import Image, ImageDraw
    except ImportError: print("Pillow가 없다. pip install pillow 뒤에 다시 실행한다", file=sys.stderr); sys.exit(2)
    try:
        d = json.load(open(sys.argv[1], encoding="utf-8")); c = d["cameras"][sys.argv[2]]; d["room"]
        d["room"]["walls"]; d["people"].items(); d["shots"]; aspect(d)
    except (OSError, ValueError, KeyError, TypeError, AttributeError, ZeroDivisionError) as e:
        print("읽을 수 없다(%s): %s" % (type(e).__name__, e), file=sys.stderr); sys.exit(2)
    (W, H), SV, _ = aspect(d); W, H = W * 3 // 2, H * 3 // 2; room = d["room"]; pos = {k: v["pos"] for k, v in d["people"].items()}
    cur = next((s for s in d["shots"] if s["cam"] == sys.argv[2]), None)
    for s in d["shots"]:
        pos.update(s.get("pos") or {})
        if s is cur: break
    look = c.get("look") or (cur or {}).get("focus") or (cur or {}).get("who") or list(pos)
    if isinstance(look, str): look = [look]
    if not isinstance(look[0], (int, float)):
        marks = {m["name"]: m["pos"] for m in d.get("landmarks", [])}; p = [pos.get(n) or marks[n] for n in look]
        look = [sum(q[0] for q in p) / len(p), sum(q[1] for q in p) / len(p)]
    cx, cy = c["pos"]; cz = arg("--height", 1.5); lens = arg("--lens", 40); pitch = math.radians(arg("--pitch", -3))
    h = math.atan2(look[1] - cy, look[0] - cx); f = lens / SV * H
    fx, fy = math.cos(h), math.sin(h)

    def cam(p):
        x, y, z = p[0] - cx, p[1] - cy, p[2] - cz
        r, dep = x * fy - y * fx, x * fx + y * fy
        return (r, z * math.cos(pitch) - dep * math.sin(pitch), dep * math.cos(pitch) + z * math.sin(pitch))

    def clip(pts, n=0.05):
        out = []
        for a, b in zip(pts, pts[1:] + pts[:1]):
            if a[2] >= n: out.append(a)
            if (a[2] >= n) != (b[2] >= n):
                t = (n - a[2]) / (b[2] - a[2]); out.append(tuple(a[i] + (b[i] - a[i]) * t for i in range(3)))
        return out
    faces = []

    def face(pts, col, bias=0.0):
        q = clip([cam(p) for p in pts])
        if len(q) > 2: faces.append((sum(v[2] ** 2 + v[0] ** 2 for v in q) / len(q) - bias, [(W / 2 + v[0] / v[2] * f, H / 2 - v[1] / v[2] * f) for v in q], tuple(col)))

    def strip(a, b, z0, z1, col, bias=0.0, n=8):          # 벽을 잘게 나눠 앞뒤를 맞춘다
        for i in range(n):
            p = [a[k] + (b[k] - a[k]) * i / n for k in (0, 1)]; q = [a[k] + (b[k] - a[k]) * (i + 1) / n for k in (0, 1)]
            face([(p[0], p[1], z0), (q[0], q[1], z0), (q[0], q[1], z1), (p[0], p[1], z1)], col, bias)
    x0, x1, y0, y1 = room["floor"]
    for i in range(12):
        for j in range(12):
            a, b = x0 + (x1 - x0) * i / 12, y0 + (y1 - y0) * j / 12; u, v = (x1 - x0) / 12, (y1 - y0) / 12
            face([(a, b, 0), (a + u, b, 0), (a + u, b + v, 0), (a, b + v, 0)], (205, 190, 205) if (i + j) % 2 else (190, 175, 192), -60)
    for w in room["walls"]: strip(w["a"], w["b"], 0, room["height"], w["color"], -40)
    for o in room.get("openings", []):
        if o.get("arch"):
            m = [(o["a"][0] + o["b"][0]) / 2, (o["a"][1] + o["b"][1]) / 2]; R = math.hypot(o["b"][0] - o["a"][0], o["b"][1] - o["a"][1]) / 2
            ux, uy = (o["b"][0] - o["a"][0]) / 2 / R, (o["b"][1] - o["a"][1]) / 2 / R
            arc = [(m[0] + ux * R * math.cos(t), m[1] + uy * R * math.cos(t), o["h"] - R + R * math.sin(t)) for t in [math.pi * k / 16 for k in range(17)]]
            face([(o["a"][0], o["a"][1], 0), (o["b"][0], o["b"][1], 0)] + arc, o["color"], -30)
        else: strip(o["a"], o["b"], 0, o["h"], o["color"], -30)
    for r in room.get("rugs", []):
        face([(r["pos"][0] + r["r"] * math.cos(t), r["pos"][1] + r["r"] * math.sin(t), .01) for t in [math.pi * k / 12 for k in range(24)]], r["color"], -20)

    def prism(poly, z0, z1, col, bias=0.0):
        for k in range(len(poly)):
            a, b = poly[k], poly[(k + 1) % len(poly)]; s = .85 + .15 * abs(math.cos(math.atan2(b[1] - a[1], b[0] - a[0])))
            face([(a[0], a[1], z0), (b[0], b[1], z0), (b[0], b[1], z1), (a[0], a[1], z1)], [int(v * s) for v in col], bias)
        face([(p[0], p[1], z1) for p in poly], [min(255, int(v * 1.06)) for v in col], bias + .02)
    for b in room.get("blocks", []):
        if "r" in b: poly = [(b["pos"][0] + b["r"] * math.cos(math.pi * k / 8), b["pos"][1] + b["r"] * math.sin(math.pi * k / 8)) for k in range(16)]
        else: (ax, ay), (bx, by) = b["min"], b["max"]; poly = [(ax, ay), (bx, ay), (bx, by), (ax, by)]
        prism(poly, b.get("z", 0), b["h"], b["color"], b.get("bias", 0))
        if b.get("glass"):
            g = b["glass"]; strip(g["a"], g["b"], g["z"], g["h"], g["color"], .3)
    if "--people" in sys.argv:
        for k, p in pos.items():
            col = (190, 140, 110) if k == list(d["people"])[0] else (235, 210, 90)
            prism([(p[0] + .2 * math.cos(math.pi * t / 6), p[1] + .2 * math.sin(math.pi * t / 6)) for t in range(12)], 0, 1.4, col); prism([(p[0] + .1 * math.cos(math.pi * t / 6), p[1] + .1 * math.sin(math.pi * t / 6)) for t in range(12)], 1.42, 1.66, col, .05)
    im = Image.new("RGB", (W, H), (225, 238, 250)); g = ImageDraw.Draw(im)
    for _, pts, col in sorted(faces, key=lambda v: -v[0]): g.polygon(pts, fill=col)
    try: im.save(sys.argv[3])
    except (OSError, ValueError) as e: print("저장할 수 없다: %s" % e, file=sys.stderr); sys.exit(2)
    print("저장", sys.argv[3])


if __name__ == "__main__":
    main()
