#!/usr/bin/env python3
"""콘티 JSON을 블렌더로 그려 움직이는 콘티, 컷 한 장 모음, 화면 검사표를 만든다(생성 없음, 크레딧 0).

쓰는 법: python3 previz.py 콘티.json 새_출력폴더 [--cuts 8,9,10] [--color identity|plain] [--arms yes|no|none]
종료 코드 0 = 검사 통과, 1 = 어긋남 있음, 2 = 실행 실패(인자, 블렌더·ffmpeg 없음, 비어 있지 않은 출력 폴더, 양식이 다른 콘티).
출력 폴더는 비어 있는 새 폴더여야 한다(덮어쓰지 않는다). 블렌더와 ffmpeg가 있어야 한다.

콘티 JSON은 conti-template.json 양식에 "room"을 더한 것이다. 컷에 더 적을 수 있는 것:
  "dur": 초(없으면 대사 글자 수로 어림)   "height": 카메라 높이   "aim": 겨눌 높이   "lens": 렌즈 고정
  "pose": {"인물A": {"body": "거울", "R": "reach", "L": "down", "prop": "carton", "must": ["R"]}}
    body  = 몸이 향하는 사람·물건 이름이나 [x, y]. 없으면 look을 따른다
    R, L  = down, hold, chest, cheek, reach, reach_side, finger, into, 또는 [앞, 왼쪽, 높이] 미터
    eye   = 이 컷의 눈높이(앉거나 쪼그릴 때)
    prop  = carton(배 높이 상자) / carton_chest(가슴 높이)
    must  = 화면에서 꼭 보여야 하는 손
  "wild": "S"  그 컷만 N·S·E·W 쪽 벽과 문·창을 치운다(카메라가 벽 밖에 설 때)
  --arms no = 팔을 뺌, none = 사람을 모두 뺌(장소 안내 그림)
  "back_ok": ["인물A"]  등을 보이고 말하는 것이 의도일 때(까닭을 reason에 적는다)
  "foreground": ["인물B"]  who에 없는 사람이 화면에 걸리는 것이 의도일 때(어깨 너머 등, check_conti.py와 같은 키)
  "center": true  한 사람 컷에서 보는 쪽 여백을 주지 않고 가운데에 둔다
  "focus": "탁자" 또는 [x, y]  who가 빈 컷에서 카메라에 look이 없을 때 볼 곳
"""
import json
import math
import os
import subprocess
import sys
import time


def aspect(d):
    """화면비. 콘티 JSON의 "aspect"("16:9" 기본, "9:16" 세로). 센서 긴 변 36mm 기준.
    돌려주는 값: (가로 픽셀, 세로 픽셀), 화면 세로에 해당하는 센서 mm, 화면 가로에 해당하는 센서 mm"""
    w, h = (int(x) for x in str(d.get("aspect", "16:9")).split(":"))
    if w <= 0 or h <= 0: raise ValueError("aspect는 16:9처럼 0보다 큰 두 수여야 한다")
    if w >= h: sv, sw, res = 36 * h / w, 36.0, (1280, round(1280 * h / w))
    else: sv, sw, res = 36.0, 36 * w / h, (round(1280 * w / h), 1280)
    return res, sv, sw

FPS = 24
FRAME_H = {"EWS": 4.5, "WS": 2.3, "MLS": 1.6, "MS": 1.2, "MCU": .8, "CU": .5, "ECU": .2}   # check_conti.py의 SIZES와 같은 값
HANDS = {"down": (.05, .24, .75), "hold": (.31, .14, 1.1), "chest": (.29, .14, 1.24), "cheek": (.14, .1, 1.4),
         "reach": (.5, .12, 1.32), "reach_side": (.5, .28, 1.36), "finger": (.28, .18, 1.38), "into": (.45, .08, 1.0)}
COLORS = {"identity": [((205, 60, 55), (150, 35, 35), (225, 95, 85)), ((235, 200, 60), (205, 160, 30), (245, 220, 110)),
                       ((60, 110, 205), (35, 70, 150), (95, 140, 225)), ((70, 165, 90), (40, 115, 60), (110, 195, 125))],
          "plain": [((190, 190, 190), (120, 120, 120), (210, 210, 210))] * 4}


def blender_path():
    """블렌더 실행 파일. 순서: 환경 변수 BLENDER, 실행 경로의 blender, 운영체제의 기본 설치 자리."""
    import glob
    import shutil
    cands = [os.environ.get("BLENDER"), shutil.which("blender"), "/Applications/Blender.app/Contents/MacOS/Blender"]
    cands += sorted(glob.glob("/Applications/Blender*/Contents/MacOS/Blender"))
    cands += sorted(glob.glob(os.path.join(os.environ.get("ProgramFiles", "C:/Program Files"), "Blender Foundation", "Blender*", "blender.exe")), reverse=True)
    for p in cands:
        if p and os.path.exists(p): return p
    fail("블렌더를 찾지 못했다. 설치하거나 환경 변수 BLENDER에 실행 파일 경로를 넣는다")


def fail(msg):
    """실행 실패는 2로 끝낸다. 1은 '구도가 어긋남'만 뜻한다."""
    print(msg, file=sys.stderr); sys.exit(2)


def launcher():
    import shutil
    if len(sys.argv) < 3 or sys.argv[1].startswith("--") or sys.argv[2].startswith("--"): print(__doc__); sys.exit(2)
    conti, out = os.path.abspath(sys.argv[1]), os.path.abspath(sys.argv[2])
    opt = {sys.argv[i][2:]: sys.argv[i + 1] for i in range(3, len(sys.argv) - 1) if sys.argv[i].startswith("--")}
    if not os.path.isfile(conti): fail("콘티 파일이 없다: " + conti)
    if os.path.isdir(out) and os.listdir(out): fail("출력 폴더가 비어 있지 않다. 새 폴더를 준다: " + out)
    blender = blender_path()                                     # 폴더를 만들기 전에 도구부터 확인한다
    if not shutil.which("ffmpeg"): fail("ffmpeg를 찾지 못했다. 설치한 뒤 다시 실행한다")
    os.makedirs(out + "/frames"); t = time.time()
    log = open(out + "/run.log", "w")
    r = subprocess.run([blender, "-b", "--factory-startup", "--python-exit-code", "3", "--python", os.path.abspath(__file__), "--",
                        conti, out, opt.get("cuts", ""), opt.get("color", "identity"), opt.get("arms", "yes")], stdout=log, stderr=subprocess.STDOUT)
    if r.returncode or not os.path.exists(out + "/컷 시간표.json"): fail("블렌더 실패(콘티 양식이 다르면 여기서 멈춘다). run.log를 본다: " + out + "/run.log")
    rep = json.load(open(out + "/컷 시간표.json", encoding="utf-8")); last = rep[-1]["f1"]
    def ff(args):
        if subprocess.run(["ffmpeg", "-v", "error", "-y"] + args).returncode: fail("ffmpeg 실패. 블렌더가 그린 frames 폴더는 남아 있다: " + out)
    ff(["-framerate", str(FPS), "-i", out + "/frames/f_%04d.jpg", "-frames:v", str(last - 1),
        "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "16", out + "/움직이는 콘티.mp4"])
    sel = "+".join("eq(n,%d)" % (c["f0"] + int((c["f1"] - c["f0"]) * .7) - 1) for c in rep); cols = min(5, len(rep))
    ff(["-i", out + "/움직이는 콘티.mp4", "-vf", "select='%s',scale=300:-1,tile=%dx%d:padding=8:color=white" % (sel, cols, math.ceil(len(rep) / cols)),
        "-frames:v", "1", "-update", "1", out + "/한눈에.jpg"])
    bad = [(c["id"], m) for c in rep for m in c["bad"]]
    L = ["# 블렌더 화면 검사", "", "**판정: %s** (어긋남 %d). 모형의 자리·크기·가림만 본 것이다. 얼굴, 연기, 소리는 보지 않았다." % ("불합격" if bad else "통과", len(bad)), "",
         "한눈에.jpg의 순서(왼쪽부터): " + ", ".join(c["id"] for c in rep), "", "| 컷 | 초 | 크기 | 렌즈 | 사람(화면 자리, 머리 높이, 얼굴 각도) | 어긋남 |", "|---|---|---|---|---|---|"]
    for c in rep:
        L.append("| %s | %.1f~%.1f | %s | %d | %s | %s |" % (c["id"], (c["f0"] - 1) / FPS, (c["f1"] - 1) / FPS, c["size"], c["lens"], "; ".join(c["people"]), "; ".join(c["bad"]) or "없음"))
    open(out + "/화면 검사.md", "w", encoding="utf-8").write("\n".join(L) + "\n")
    print("%s, 어긋남 %d, %.1f초 걸림, 길이 %.1f초" % ("불합격" if bad else "통과", len(bad), time.time() - t, (last - 1) / FPS))
    for i, m in bad: print("-", i, m)
    sys.exit(1 if bad else 0)


def scene():
    import bpy
    from bpy_extras.object_utils import world_to_camera_view
    from mathutils import Vector
    conti, out, cuts, color, arms = sys.argv[sys.argv.index("--") + 1:][:5]
    d = json.load(open(conti, encoding="utf-8")); RES, SV, SW = aspect(d); only = [c for c in cuts.split(",") if c]
    bpy.ops.wm.read_factory_settings(use_empty=True); sc = bpy.context.scene
    sc.render.engine = "BLENDER_WORKBENCH"; sc.render.resolution_x, sc.render.resolution_y = RES; sc.render.resolution_percentage = 100; sc.display.render_aa = "8"; sc.render.use_sequencer = sc.render.use_compositing = False
    sc.render.fps = FPS; sh = sc.display.shading; sh.light = "STUDIO"; sh.color_type = "OBJECT"; sh.show_shadows = sh.show_cavity = False
    sc.world = bpy.data.worlds.new("w"); sh.background_type = "VIEWPORT"; sh.background_color = (.8, .88, .95)
    sc.view_settings.view_transform = "Standard"; sc.render.image_settings.file_format = "JPEG"; sc.render.image_settings.quality = 90
    col = lambda c: tuple(min(1, (v / 255) ** 1.25) for v in c) + (1,)

    def add(name, verts, faces, c, parent=None, smooth=False):
        m = bpy.data.meshes.new(name); m.from_pydata([tuple(v) for v in verts], [], faces); m.update()
        if smooth: m.shade_smooth()
        o = bpy.data.objects.new(name, m); o.color = col(c); sc.collection.objects.link(o); o.parent = parent; return o

    def box(a, b, c, p=None, name="box"):
        v = [(x, y, z) for z in (a[2], b[2]) for x, y in ((a[0], a[1]), (b[0], a[1]), (b[0], b[1]), (a[0], b[1]))]
        return add(name, v, [(3, 2, 1, 0), (4, 5, 6, 7), (0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7)], c, p)

    def tube(a, b, r1, r2, c, p=None, n=16, name="tube"):
        a, b = Vector(a), Vector(b); ax = (b - a).normalized(); u = ax.orthogonal().normalized(); w = ax.cross(u); vs = []
        for q, r in ((a, r1), (b, r2)): vs += [q + (u * math.cos(2 * math.pi * k / n) + w * math.sin(2 * math.pi * k / n)) * r for k in range(n)]
        return add(name, vs, [(k, (k + 1) % n, n + (k + 1) % n, n + k) for k in range(n)] + [tuple(range(n))[::-1], tuple(range(n, 2 * n))], c, p, True)

    def ball(q, r, c, p=None, sx=1, sy=1, sz=1, n=16, name="ball"):
        vs, fs = [], []
        for i in range(n + 1):
            for k in range(n):
                t, u = math.pi * i / n, 2 * math.pi * k / n
                vs.append((q[0] + r * sx * math.sin(t) * math.cos(u), q[1] + r * sy * math.sin(t) * math.sin(u), q[2] + r * sz * math.cos(t)))
        for i in range(n):
            for k in range(n): fs.append((i * n + k, (i + 1) * n + k, (i + 1) * n + (k + 1) % n, i * n + (k + 1) % n))
        return add(name, vs, fs, c, p, True, )
    R = d["room"]; x0, x1, y0, y1 = R["floor"]; H = R["height"]
    add("floor", [(x0, y0, 0), (x1, y0, 0), (x1, y1, 0), (x0, y1, 0)], [(0, 1, 2, 3)], (205, 190, 205))
    add("ceil", [(x0, y0, H), (x1, y0, H), (x1, y1, H), (x0, y1, H)], [(3, 2, 1, 0)], (225, 235, 245))
    sides = {k: [] for k in "NSEW"}

    def side(ob, a, b):
        if abs(a[1] - b[1]) < .2: sides["S" if abs(a[1] - y0) < .3 else "N"].append(ob)
        else: sides["W" if abs(a[0] - x0) < .3 else "E"].append(ob)
    for w in R["walls"]:
        a, b = w["a"], w["b"]; o = add("wall", [(*a, 0), (*b, 0), (*b, H), (*a, H)], [(0, 1, 2, 3)], w["color"]); side(o, a, b)
    for o in R.get("openings", []):
        a, b, h = o["a"], o["b"], o["h"]; mx, my = (a[0] + b[0]) / 2, (a[1] + b[1]) / 2; L = math.hypot(b[0] - a[0], b[1] - a[1]) / 2
        ux, uy = (b[0] - a[0]) / 2 / L, (b[1] - a[1]) / 2 / L
        top = [(mx + ux * L * math.cos(t), my + uy * L * math.cos(t), h - L + L * math.sin(t)) for t in [math.pi * k / 16 for k in range(17)]] if o.get("arch") else [(*b, h), (*a, h)]
        v = [(*a, 0), (*b, 0)] + top; side(add("open", v, [tuple(range(len(v)))], o["color"]), a, b)
    for r in R.get("rugs", []): tube((*r["pos"], .004), (*r["pos"], .02), r["r"], r["r"], r["color"], n=32, name="rug")
    for b in R.get("blocks", []):
        z = b.get("z", 0)
        if "r" in b: tube((*b["pos"], z), (*b["pos"], b["h"]), b["r"], b["r"], b["color"], n=24, name="block")
        else: box((*b["min"], z), (*b["max"], b["h"]), b["color"], name="block")
        g = b.get("glass")
        if g:
            xs, ys = sorted((g["a"][0], g["b"][0])), sorted((g["a"][1], g["b"][1]))
            box((xs[0] - (.01 if xs[0] == xs[1] else 0), ys[0] - (.01 if ys[0] == ys[1] else 0), g["z"]), (xs[1] + (.01 if xs[0] == xs[1] else 0), ys[1] + (.01 if ys[0] == ys[1] else 0), g["h"]), g["color"], name="glass")
    names = list(d["people"]); eye = {n: d["people"][n].get("eye", 1.5) for n in names}
    marks = {m["name"]: m["pos"] for m in d.get("landmarks", [])}; pos = {n: list(d["people"][n]["pos"]) for n in names}
    yaw = lambda p, q: math.atan2(q[1] - p[1], q[0] - p[0])

    def where(ref, fb=None):
        if isinstance(ref, (list, tuple)):
            if ref and isinstance(ref[0], str):                  # 이름 여러 개면 그 자리들의 가운데(check_conti.py와 같게)
                pts = [q for q in (pos.get(r) or marks.get(r) for r in ref) if q]
                return [sum(q[i] for q in pts) / len(pts) for i in (0, 1)] if pts else fb
            return list(ref)
        return pos.get(ref) or marks.get(ref) or fb

    def limb(a, b, l, pole, r, c, p, tag):
        a, b = Vector(a), Vector(b); D = b - a; n = min(D.length, 2 * l * .999); D = D.normalized(); h = math.sqrt(max(l * l - (n / 2) ** 2, 0))
        k = (pole - D * pole.dot(D)).normalized(); e = a + D * n / 2 + k * h
        tube(a, e, r, r * .85, c, p, name=tag + "팔"); ball(e, r * .85, c, p, name=tag + "팔"); tube(e, a + D * n, r * .85, r * .65, c, p, name=tag + "팔"); return a + D * n

    def man(name, yb, yh, pose):
        top, hair, skirt = COLORS[color][names.index(name) % 4]; s = (pose.get("eye") or eye[name]) / 1.52; skin = (238, 200, 178)
        E = bpy.data.objects.new(name, None); sc.collection.objects.link(E); E.rotation_euler = (0, 0, yb)   # 앞 = +x
        tube((0, 0, .88 * s), (0, 0, 1.28 * s), .135 * s, .17 * s, top, E, name=name + "몸"); ball((0, 0, 1.28 * s), .17 * s, top, E, .7, 1.12, .5, name=name + "몸")
        tube((0, 0, .95 * s), (0, 0, .5 * s), .14 * s, .23 * s, skirt, E, name=name + "몸")
        for y in (-.09, .09):
            tube((0, y * s, .55 * s), (0, y * s, .06), .065 * s, .045 * s, skin, E, name=name + "다리"); box((-.08, y * s - .045, 0), (.16, y * s + .045, .08), (250, 250, 250), E, name + "발")
        tube((0, 0, 1.3 * s), (.01, 0, 1.43 * s), .055 * s, .055 * s, skin, E, name=name + "목")
        Hd = bpy.data.objects.new(name + "머리", None); sc.collection.objects.link(Hd); Hd.parent = E; Hd.location = (.02, 0, 1.5 * s); Hd.scale = (max(s, .82),) * 3 if s < .9 else (1, 1, 1)
        dy = (yh - yb + math.pi) % (2 * math.pi) - math.pi; Hd.rotation_euler = (0, 0, max(-1.35, min(1.35, dy)))
        ball((0, 0, .03), .105, skin, Hd, .95, .8, 1.18, name=name + "얼굴"); ball((-.045, 0, .06), .108, hair, Hd, .95, .92, 1.02, name=name + "머리칼")
        tube((.09, 0, 0), (.125, 0, -.02), .018, .01, skin, Hd, name=name + "얼굴")
        for y in (-.036, .036): ball((.09, y, .025), .013, (30, 30, 35), Hd, name=name + "얼굴")
        tube((.083, -.025, -.055), (.083, .025, -.055), .007, .007, (190, 90, 95), Hd, name=name + "얼굴")
        tube((-.07, 0, .05), (-.1, 0, -.28), .095, .08, hair, Hd, name=name + "머리칼"); tips = {}
        for sg, key in ((1, "L"), (-1, "R")):
            q = pose.get(key, "hold" if pose.get("prop") == "carton" else "chest" if pose.get("prop") else "down")
            T = Vector((q[0], q[1], q[2])) if not isinstance(q, str) else Vector((HANDS[q][0], sg * HANDS[q][1], HANDS[q][2]))
            e = limb(Vector((0, sg * .19 * s, 1.27 * s)), T, .29 * s, Vector((-.5, sg * .6, -.6)), .052 * s, top, E, name + key)
            o = ball(e, .045 * s, skin, E, name=name + key + "손"); tips[key] = (o, e)
            if q in ("reach", "reach_side", "finger", "cheek"):
                f = Vector((0, 0, 1)) if q == "finger" else (T - Vector((0, sg * .19 * s, 1.27 * s))).normalized(); tube(e, e + f * .1, .013, .009, skin, E, name=name + key + "손")
        if pose.get("prop"):
            z = 1.17 if pose["prop"] == "carton_chest" else 1.02; box((.24, -.13, z * s), (.4, .13, (z + .17) * s), (240, 150, 180), E, name + "소품")
        return E, Hd, tips
    f, rep, last = 1, [], {n: {} for n in names}
    for s in d["shots"]:
        start = {n: list(pos[n]) for n in names}; pos.update({n: list(v) for n, v in (s.get("pos") or {}).items()})
        for n, p in (s.get("pose") or {}).items(): last[n] = p
        if only and s["id"] not in only: continue
        syl = sum(sum(ch.isalnum() for ch in l["text"].split("(")[0]) for l in (s.get("lines") or []) if not l.get("off")); dur = s.get("dur") or max(1.6, syl / 6 + 1.0); e = f + round(dur * FPS)
        fig = {}
        for n in names:
            p = pos[n]; oth = next((pos[m] for m in names if m != n), [0, 0]); lt = where((s.get("look") or {}).get(n), None) or where(last[n].get("body")) or oth
            tb = where(last[n].get("body")) or lt; E, Hd, tips = man(n, yaw(p, tb), yaw(p, lt), last[n]); fig[n] = (Hd, tips)
            mv = n in s.get("move", []); E.location = (*(start[n] if mv else p), 0); E.keyframe_insert("location", frame=f)
            E.location = (*p, 0); E.keyframe_insert("location", frame=f + (round(dur * FPS * .75) if mv else 1))
            if arms == "none":
                for ob in list(E.children_recursive):
                    if ob.type == "MESH": ob.scale = (0, 0, 0)
            if arms == "no":
                for ob in list(E.children_recursive):
                    if ob.type == "MESH" and any(k in ob.name for k in (n + "L", n + "R")): ob.scale = (0, 0, 0)
            for ob in [E] + list(E.children_recursive):
                for fr, v in ((0, True), (f, False), (e, True)):
                    ob.hide_render = ob.hide_viewport = v; ob.keyframe_insert("hide_render", frame=fr); ob.keyframe_insert("hide_viewport", frame=fr)
        for k in "NSEW":
            for ob in sides[k]:
                hid = k in (s.get("wild") or "")
                for fr, v in ((f, hid), (e, False)):
                    ob.hide_render = ob.hide_viewport = v; ob.keyframe_insert("hide_render", frame=fr); ob.keyframe_insert("hide_viewport", frame=fr)
        c = d["cameras"][s["cam"]]; cx, cy = c["pos"]; h = FRAME_H[s["size"]]; who = s["who"]
        L = where(c.get("look") or s.get("focus")) if (c.get("look") or s.get("focus")) else None
        if L is None: L = [sum(pos[w][i] for w in who) / len(who) for i in (0, 1)]
        tgt = pos[who[0]] if len(who) == 1 else L; dist = math.hypot(tgt[0] - cx, tgt[1] - cy); lens = s.get("lens") or SV * dist / h; ey = (last[who[0]].get("eye") or eye[who[0]]) if who else 1.35
        want = lens
        if len(who) > 1 and not s.get("lens"):
            a = yaw((cx, cy), L)
            for w in who:
                vx, vy = pos[w][0] - cx, pos[w][1] - cy; dep = vx * math.cos(a) + vy * math.sin(a); lat = abs(-vx * math.sin(a) + vy * math.cos(a)) + .28
                lens = min(lens, dep * (SW / 2) / lat)
        if len(who) == 1 and not c.get("look") and not s.get("center") and s["size"] not in ("ECU",):   # 보는 쪽을 비운다
            lk = where((s.get("look") or {}).get(who[0]), None)
            if lk:
                a = yaw((cx, cy), pos[who[0]]); rx, ry = math.sin(a), -math.cos(a); gx, gy = lk[0] - pos[who[0]][0], lk[1] - pos[who[0]][1]
                k = (gx * rx + gy * ry) / (math.hypot(gx, gy) or 1) * .2 * (SV * dist / lens) * SW / SV; L = [L[0] + rx * k, L[1] + ry * k]
        h = SV * dist / lens; cz = s.get("height") or {"WS": 1.35, "EWS": 1.5, "ECU": 1.4}.get(s["size"], ey)
        az = s.get("aim") or ({"WS": h / 2 - .12, "EWS": h / 2 - .3, "ECU": 1.3}.get(s["size"]) if len(who) != 1 or s["size"] in ("WS", "EWS", "ECU") else ey - h / 6)
        if az is None: az = ey - h / 5
        cam = bpy.data.cameras.new("c" + s["id"]); cam.sensor_fit = "VERTICAL"; cam.sensor_height = SV; cam.lens = lens; cam.clip_start = .03
        co = bpy.data.objects.new("c" + s["id"], cam); sc.collection.objects.link(co); co.location = (cx, cy, cz)
        co.rotation_euler = (Vector((*L, az)) - Vector((cx, cy, cz))).to_track_quat("-Z", "Y").to_euler()
        mk = sc.timeline_markers.new(s["id"], frame=f); mk.camera = co
        rep.append({"id": s["id"], "size": s["size"], "lens": round(lens), "f0": f, "f1": e, "people": [], "bad": [], "_": (s, co, fig, want)}); f = e
    sc.frame_start, sc.frame_end = 1, f - 1; sc.camera = rep[0]["_"][1]
    for c in rep:                                                # 화면 검사: 컷 끝 쪽에서 본다
        s, co, fig, want = c.pop("_"); sc.frame_set(c["f0"] + int((c["f1"] - c["f0"]) * .85)); sc.camera = co; dg = bpy.context.evaluated_depsgraph_get(); bpy.context.view_layer.update()
        org = co.matrix_world.translation

        def seen(pt, pre):
            v = world_to_camera_view(sc, co, pt); inside = 0 < v.x < 1 and 0 < v.y < 1 and v.z > 0
            dr = pt - org; hit, _, _, _, ob, _ = sc.ray_cast(dg, org + dr.normalized() * .05, dr.normalized(), distance=dr.length + .2)
            return v, inside, (ob.name if hit and ob else "")
        speak = [l["who"] for l in (s.get("lines") or []) if not l.get("off")]
        for n in ([k for k in names if k not in s["who"] and k not in s.get("foreground", [])] if arms != "none" else []):
            v, ins, ob = seen(fig[n][0].matrix_world @ Vector((.1, 0, .02)), n)     # who에 없는 사람의 머리가 화면에 보이면 적는다
            if ins and (not ob or ob.startswith(n)): c["bad"].append("%s가 who에 없는데 머리가 화면에 보임(who나 foreground에 넣거나 카메라를 옮긴다)" % n)
        for n in (s["who"] if arms != "none" else []):
            Hd, tips = fig[n]; m = Hd.matrix_world; ctr = m @ Vector((.1, 0, .02)); v, ins, ob = seen(ctr, n); top = world_to_camera_view(sc, co, m @ Vector((0, 0, .16))); bot = world_to_camera_view(sc, co, m @ Vector((0, 0, -.1)))
            fw = (m.to_3x3() @ Vector((1, 0, 0))).normalized(); ang = math.degrees(fw.angle(org - m.translation)); hh = abs(top.y - bot.y)
            c["people"].append("%s %d%%,%d%% 머리 %.0f%% 얼굴 %d도" % (n, v.x * 100, (1 - v.y) * 100, hh * 100, ang))
            if not ins: c["bad"].append("%s 얼굴이 화면 밖" % n)
            elif not .09 < v.x < .91: c["bad"].append("%s 얼굴이 화면 끝에 걸림" % n)
            if n in speak and ang > 85 and n not in s.get("back_ok", []): c["bad"].append("%s가 말하는데 얼굴이 %d도 돌아가 있음" % (n, ang))
            if ob and not ob.startswith(n) and ang < 95: c["bad"].append("%s 얼굴이 %s에 가림" % (n, ob.split(".")[0]))
            if ob.startswith(n) and ("팔" in ob or "손" in ob) and ang < 95 and n in speak: c["bad"].append("%s 얼굴을 자기 %s이 가림" % (n, ob.split(".")[0][len(n):]))
            if top.y > 1.04 and s["size"] not in ("ECU", "CU"): c["bad"].append("%s 머리 위가 잘림" % n)
            if s["size"] in ("WS", "EWS") and n == s["who"][0]:
                ft = world_to_camera_view(sc, co, Vector((m.translation.x, m.translation.y, .02)))
                if ft.y < -.02: c["bad"].append("%s 발이 잘려 풀샷이 아님" % n)
            if hh < .05: c["bad"].append("%s 머리가 화면의 %.0f%%로 너무 작음(얼굴이 뭉개짐)" % (n, hh * 100))
        for n, p in (s.get("pose") or {}).items():
            for key in p.get("must", []) if arms == "yes" else []:
                o, e0 = fig[n][1][key]; pt = o.matrix_world @ e0; v, ins, ob = seen(pt, n)
                if not ins: c["bad"].append("%s %s손이 화면 밖" % (n, key))
                elif ob and not ob.startswith(n + key): c["bad"].append("%s %s손이 %s에 가림" % (n, key, ob.split(".")[0]))
        if want / c["lens"] > 1.35: c["bad"].append("두 사람을 다 넣으려면 %dmm가 필요해 정한 크기(%s)보다 훨씬 넓음" % (c["lens"], s["size"]))
    json.dump(rep, open(out + "/컷 시간표.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    sc.camera = [m.camera for m in sc.timeline_markers if m.frame == 1][0]
    bpy.ops.wm.save_as_mainfile(filepath=out + "/콘티.blend"); sc.render.filepath = out + "/frames/f_"; bpy.ops.render.render(animation=True)


if __name__ == "__main__":
    try:
        import bpy  # noqa: F401
    except ImportError:
        launcher()
    else:
        scene()
