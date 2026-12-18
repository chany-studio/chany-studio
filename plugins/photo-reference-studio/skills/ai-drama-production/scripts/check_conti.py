#!/usr/bin/env python3
"""콘티 JSON을 읽어 구도·컷·카메라 원칙을 검사하고, 컷마다 화면에 보여야 할 것을 적는다.

쓰는 법: python3 check_conti.py 콘티.json [--out 결과.md]
나가는 값: 0 통과, 1 어긋난 컷 있음, 2 실행 실패(인자가 틀렸거나 파일을 읽을 수 없거나 양식이 다름)

좌표는 미터, 위가 북쪽(y가 커짐). 계산은 평면도만 본다. 가구의 생김새, 얼굴, 실제 그림은 보지 않는다.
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

SIZES = {"EWS": (1, 4.5, "롱샷"), "WS": (2, 2.3, "풀샷"), "MLS": (3, 1.6, "니샷"), "MS": (4, 1.2, "웨이스트샷"),
         "MCU": (5, 0.8, "바스트샷"), "CU": (6, 0.5, "클로즈업"), "ECU": (7, 0.2, "익스트림 클로즈업")}
TRANS = {"시작", "하드컷", "J컷", "L컷", "동작컷", "시선컷", "삽입컷", "매치컷", "점프컷", "교차컷", "디졸브", "빈 화면"}
MIN_DIST = 1.2       # 대화하는 사람 사이(미터)
ON_AXIS = 12         # 축 위 중립으로 보는 각도
LENS = (20, 150)     # 이 밖이면 그 자리에서 그 크기를 잡기 어렵다


def sub(a, b): return (a[0] - b[0], a[1] - b[1])
def norm(v): return math.hypot(v[0], v[1])
def ang(v): return math.degrees(math.atan2(v[1], v[0]))
def dang(a, b): return abs((a - b + 180) % 360 - 180)


class Conti:
    def __init__(self, d):
        self.d, self.bad, self.warn, self.rows = d, [], [], []
        self.people = {k: tuple(v["pos"]) for k, v in d["people"].items()}
        self.marks = {m["name"]: tuple(m["pos"]) for m in d.get("landmarks", [])}
        self.cams = d["cameras"]

    def fail(self, sid, kind, why): self.bad.append((sid, kind, why))
    def note(self, sid, kind, why): self.warn.append((sid, kind, why))

    def place(self, name, pos):
        if isinstance(name, (list, tuple)): return tuple(name)
        if name in pos: return pos[name]
        if name in self.marks: return self.marks[name]
        raise KeyError("모르는 이름: %s" % name)

    def cam(self, shot, pos):
        c = self.cams[shot["cam"]]
        who = shot.get("who") or []
        look = c.get("look") or shot.get("focus") or who or list(pos)
        if isinstance(look, str): look = [look]
        pts = [tuple(look)] if look and isinstance(look[0], (int, float)) else [self.place(n, pos) for n in look]
        return tuple(c["pos"]), (sum(p[0] for p in pts) / len(pts), sum(p[1] for p in pts) / len(pts))

    @staticmethod
    def screen(cp, look, p):
        """(오른쪽 +, 화면 중심에서 벌어진 각도, 앞 거리)"""
        f, v = sub(look, cp), sub(p, cp)
        fn = norm(f) or 1e-6
        depth = (v[0] * f[0] + v[1] * f[1]) / fn
        right = (v[0] * f[1] - v[1] * f[0]) / fn
        return right, math.degrees(math.atan2(right, depth)), depth

    def run(self):
        d, shots = self.d, self.d["shots"]
        for s in shots:                                          # 그리는 도구(previz.py)가 받지 못하는 양식은 여기서 멈춘다
            if not isinstance(s.get("who"), list): raise ValueError("컷 %s: who가 없다. 사람이 없는 컷은 빈 목록 []으로 적는다" % s.get("id"))
            if not s["who"] and not (self.cams[s["cam"]].get("look") or s.get("focus")): raise ValueError("컷 %s: who가 비었으면 카메라의 look이나 컷의 focus로 볼 곳을 적는다" % s.get("id"))
        pos, prev, axis_sign = dict(self.people), None, None
        seen_at, run_size, sides = {}, 0, []
        for s in shots:
            sid = s["id"]
            before = dict(pos)
            for k, v in (s.get("pos") or {}).items(): pos[k] = tuple(v)
            size = s.get("size")
            if size not in SIZES:
                self.fail(sid, "크기", "크기 이름이 없다(%s 가운데 하나)" % ", ".join(SIZES)); continue
            rung, height, kname = SIZES[size]
            for key, label in (("reason", "넘어오는 까닭"), ("trans", "전환"), ("action", "하는 일"), ("end", "끝 상태")):
                if not str(s.get(key, "")).strip(): self.fail(sid, "빈칸", "%s이(가) 비었다" % label)
            if s.get("trans") and s["trans"] not in TRANS:
                self.fail(sid, "전환", "모르는 전환 이름 '%s'" % s["trans"])
            if s.get("trans") == "매치컷" and not s.get("match"): self.fail(sid, "전환", "매치컷인데 무엇 하나를 맞추는지(match)가 없다")
            if s.get("trans") == "점프컷" and not s.get("jump_reason"): self.fail(sid, "전환", "점프컷인데 시간을 건너뛰는 까닭(jump_reason)이 없다")
            cp, look = self.cam(s, pos)
            dist = norm(sub(look, cp))
            who = s.get("who") or []
            # 크기를 그 자리에서 잡을 수 있는가(긴 변 36mm 센서 기준 환산)
            _, SV, SW = aspect(self.d); lens = SV * dist / height
            if not s.get("lens_reason") and (lens < LENS[0] or lens > LENS[1]):
                self.fail(sid, "카메라 자리", "거리 %.1fm에서 %s를 잡으려면 %.0fmm가 된다. 카메라를 옮긴다" % (dist, kname, lens))
            half = math.degrees(math.atan((12 if SW < SV else SW / 2) / max(lens, 1)))      # 화면 가로 반각(세로 화면은 현장 값 12 유지)

            # 옮겨 가는 모습 없이 자리가 바뀌었는가
            for k, p in pos.items():
                if k in before and norm(sub(p, before[k])) > 0.4 and k not in (s.get("move") or []):
                    self.fail(sid, "이동", "%s의 자리가 %.1fm 바뀌었는데 옮겨 가는 모습(move)이 없다" % (k, norm(sub(p, before[k]))))

            # 축
            ax = s.get("axis", d.get("axis"))
            if ax and len(ax) == 2 and all(a in pos for a in ax):
                a, b = pos[ax[0]], pos[ax[1]]
                v, w = sub(b, a), sub(cp, a)
                cross = v[0] * w[1] - v[1] * w[0]
                off = dang(ang(v), ang(sub(look, cp)))
                neutral = min(off, 180 - off) < ON_AXIS
                sign = 0 if neutral else (1 if cross > 0 else -1)
                key = tuple(sorted(ax))
                if axis_sign and axis_sign[0] == key and sign and axis_sign[1] and sign != axis_sign[1] and not s.get("axis_reset"):
                    self.fail(sid, "180도", "카메라가 %s–%s 선을 넘었다. 넘기는 방법(axis_reset)이 없다" % tuple(ax))
                if sign or not axis_sign or axis_sign[0] != key: axis_sign = (key, sign or (axis_sign[1] if axis_sign and axis_sign[0] == key else 0))

            # 화면에 걸리는 사람, 화면 자리
            inframe = []
            for k, p in pos.items():
                r, a, dep = self.screen(cp, look, p)
                if dep > 0.15 and abs(a) <= half + math.degrees(math.atan(0.22 / max(dep, 0.2))):
                    inframe.append((k, r, a, dep))
                elif k in who:
                    self.fail(sid, "구도", "%s이(가) 이 카메라 화면 밖이다(가운데에서 %.0f도, 반각 %.0f도)" % (k, a, half))
            for k, r, a, dep in inframe:
                if k not in who and k not in (s.get("foreground") or []) and size != "ECU":
                    self.fail(sid, "구도", "%s이(가) 화면에 걸린다(%s). who나 foreground에 넣거나 카메라를 옮긴다" % (k, "오른쪽" if r > 0 else "왼쪽"))
            names = {k: (r, a) for k, r, a, _ in inframe}

            # 거리
            talk = [p for p in (s.get("talk") or ax or []) if p in pos]
            for i in range(len(talk)):
                for j in range(i + 1, len(talk)):
                    g = norm(sub(pos[talk[i]], pos[talk[j]]))
                    if g < MIN_DIST and not s.get("dist_reason"):
                        self.fail(sid, "거리", "%s–%s %.1fm. %.1fm보다 가깝다(까닭 dist_reason 없음)" % (talk[i], talk[j], g, MIN_DIST))

            # 시선
            gaze = {}
            for k, t in (s.get("look") or {}).items():
                if k not in pos: continue
                tp = self.place(t, pos)
                g, f = sub(tp, pos[k]), sub(look, cp)
                fn, gn = norm(f) or 1e-6, norm(g) or 1e-6
                side = (g[0] * f[1] - g[1] * f[0]) / (fn * gn)
                toward = -(g[0] * f[0] + g[1] * f[1]) / (fn * gn)
                if abs(side) < 0.2:
                    gaze[k] = "카메라 쪽" if toward > 0 else "안쪽(등)"
                    if toward > 0 and not s.get("to_camera") and k in who:
                        self.fail(sid, "시선", "%s이(가) %s을(를) 보면 거의 카메라를 본다" % (k, t))
                else:
                    gaze[k] = "오른쪽" if side > 0 else "왼쪽"
            if prev:
                for k, t in (s.get("look") or {}).items():
                    back = (prev["s"].get("look") or {}).get(t) if isinstance(t, str) else None
                    if back == k and gaze.get(k) in ("왼쪽", "오른쪽") and gaze.get(k) == prev["gaze"].get(t):
                        self.fail(sid, "시선", "%s와 %s이(가) 이웃한 컷에서 같은 %s을 본다. 서로 보는 것이 아니다" % (t, k, gaze[k]))

            # 30도·두 단계, 이웃 크기
            if prev and s.get("trans") != "점프컷":
                same = [k for k in who if k in prev["who"]]
                if same and size != "ECU" and prev["size"] != "ECU":
                    k = same[0]
                    moved = dang(ang(sub(cp, pos[k])), ang(sub(prev["cp"], prev["pos"][k])))
                    step = abs(rung - prev["rung"])
                    if not s.get("axial_reason"):
                        if moved < 30: self.fail(sid, "30도", "%s을(를) 이어서 잡는데 각도가 %.0f도만 바뀐다(까닭 axial_reason 없음)" % (k, moved))
                        if step < 2: self.fail(sid, "두 단계", "%s을(를) 이어서 잡는데 %s에서 %s로 %d단계만 바뀐다(까닭 axial_reason 없음)" % (k, SIZES[prev["size"]][2], kname, step))
                if rung == prev["rung"] and not s.get("same_size_reason"):
                    self.fail(sid, "이웃 크기", "앞 컷과 같은 %s다(까닭 same_size_reason 없음)" % kname)
                elif not same and abs(rung - prev["rung"]) == 1:
                    if prev["rung"] <= 2: self.fail(sid, "두 단계", "%s 다음이 %s로 한 단계만 바뀐다" % (SIZES[prev["size"]][2], kname))
                    else: self.note(sid, "한 단계", "다른 인물이지만 %s→%s 한 단계" % (SIZES[prev["size"]][2], kname))
            run_size = run_size + 1 if prev and rung == prev["rung"] else 1
            if run_size >= 3: self.fail(sid, "반복", "같은 크기가 %d번 이어진다" % run_size)

            # 대사
            lines = s.get("lines") or []
            speakers = {l["who"] for l in lines if not l.get("off")}
            if len(speakers) > 1: self.fail(sid, "대사", "한 컷에서 화면 안 화자가 %d명이다" % len(speakers))
            for l in lines:
                if not l.get("off") and l["who"] not in who: self.fail(sid, "대사", "%s이(가) 말하는데 화면에 없다(화면 밖이면 off)" % l["who"])
            if who and any(not (s.get("hands") or {}).get(k) for k in who) and size not in ("CU", "ECU", "EWS"):
                self.note(sid, "손", "손이 하는 일이 없는 사람: %s" % ", ".join(k for k in who if not (s.get("hands") or {}).get(k)))

            # 보여야 할 것
            back = []
            far = max([dep for _, _, _, dep in inframe], default=dist)
            for n, p in self.marks.items():
                r, a, dep = self.screen(cp, look, p)
                if dep > 0.1 and abs(a) <= half + math.degrees(math.atan(0.5 / max(dep, 0.3))):
                    back.append((a, n, "뒤" if dep > far - 0.2 else "앞"))
            back.sort()
            light = ""
            if d.get("light"):
                r, a, dep = self.screen(cp, look, tuple(d["light"]["pos"]))
                light = "%s: %s" % (d["light"].get("name", "주광"), "화면 " + ("오른쪽" if a > 0 else "왼쪽") + (" 뒤" if abs(a) < 90 else " 앞(카메라 쪽)") if abs(a) > 12 and abs(a) < 168 else ("화면 정면 뒤(역광)" if abs(a) <= 12 else "카메라 뒤(정면광)"))
            self.rows.append(dict(id=sid, size=kname, cam=s["cam"], lens=lens, dist=dist,
                                  people=["%s %s%s" % (k, "오른쪽" if a > half * .25 else "왼쪽" if a < -half * .25 else "가운데", (", %s을 봄" % gaze[k]) if k in gaze else "") for k, r, a, _ in sorted(inframe, key=lambda x: x[2])],
                                  back=["%s(%s)" % (n, w) for _, n, w in back], light=light, trans=s.get("trans", ""), reason=s.get("reason", "")))
            prev = dict(s=s, who=who, size=size, rung=rung, cp=cp, pos=dict(pos), gaze=gaze)

        n = sum(len(s.get("lines") or []) for s in shots)
        tr = [s.get("trans") for s in shots]
        if n > 4 and not any(t in ("J컷", "L컷") for t in tr): self.fail("장면", "편집", "대사 %d줄인데 J컷·L컷이 하나도 없다" % n)
        if tr.count("점프컷") > 1: self.fail("장면", "편집", "점프컷이 %d번이다" % tr.count("점프컷"))
        if not any(s.get("size") in ("WS", "EWS") for s in shots): self.fail("장면", "구도", "자리와 거리를 보여 주는 넓은 컷이 없다")
        if n > 3 and not any(any(l.get("off") for l in (s.get("lines") or [])) for s in shots): self.fail("장면", "반응", "말하지 않는 사람의 얼굴 위로 말이 흐르는 컷이 없다")
        return self

    def report(self):
        out = ["# 콘티 검사: %s" % self.d.get("scene", ""), "",
               "**판정: %s** (어긋남 %d, 살필 것 %d). 평면도 계산만 한 것이고 그림·재생은 보지 않았다." % ("불합격" if self.bad else "통과", len(self.bad), len(self.warn)), ""]
        if self.bad: out += ["| 컷 | 원칙 | 무엇이 |", "|---|---|---|"] + ["| %s | %s | %s |" % b for b in self.bad] + [""]
        if self.warn: out += ["살필 것: " + " / ".join("%s번 %s" % (a, c) for a, _, c in self.warn), ""]
        out += ["## 컷마다 화면에 보여야 할 것(지시문 배경 문장의 재료)", "", "| 컷 | 크기·카메라 | 사람(왼쪽부터) | 물건·벽(왼쪽부터) | 빛 | 전환 |", "|---|---|---|---|---|---|"]
        for r in self.rows:
            out.append("| %s | %s, %s(%.1fm, 약 %.0fmm) | %s | %s | %s | %s: %s |" % (r["id"], r["size"], r["cam"], r["dist"], r["lens"], " / ".join(r["people"]) or "없음", ", ".join(r["back"]) or "좌표에 적힌 것 없음", r["light"], r["trans"], r["reason"]))
        return "\n".join(out) + "\n"


def main():
    args = sys.argv[1:]; out = None
    if "--out" in args:
        i = args.index("--out")
        if i + 1 >= len(args): print("--out 뒤에 결과 파일 경로가 없다", file=sys.stderr); return 2
        out = args[i + 1]; del args[i:i + 2]
    if len(args) != 1:
        print(__doc__); return 2
    try:
        c = Conti(json.load(open(args[0], encoding="utf-8"))).run(); t = c.report()
    except (OSError, ValueError, KeyError, TypeError, AttributeError, IndexError) as e:   # 양식이 다른 입력도 2로 끝낸다(1은 '어긋난 컷'만 뜻한다)
        print("읽을 수 없다(%s): %s" % (type(e).__name__, e), file=sys.stderr); return 2
    if out:
        try: open(out, "w", encoding="utf-8").write(t)
        except OSError as e: print("결과를 쓸 수 없다: %s" % e, file=sys.stderr); return 2
    print(t)
    return 1 if c.bad else 0


if __name__ == "__main__":
    sys.exit(main())
