#!/usr/bin/env python3
"""Local edit checks for one rendered film against its edit table.

Frame numbers are zero-based and every interval is start-inclusive, end-exclusive.

  check_edit.py edit.json --queue-only [--exclude ID ...] [--out queue.json]
      checks the edit table and lists the frames and cut boundaries a person still has to view
  check_edit.py edit.json --video film.mp4 [--layers DIR] [--same-audio-as old.mp4]
                          [--same-video-as old.mp4] [--out report.json]
      also checks the file's size, frame rate, frame count, frame times and decoding,
      a transparent title layer, and whether a stream was carried over unchanged

Exit codes: 0 the named checks passed, 1 a check found a mismatch,
2 the check could not run (bad arguments, unreadable input, missing ffmpeg, ffprobe or Pillow).
A pass covers the named technical items only. It is never a viewing, a listening or an editorial verdict.
"""
import argparse
import hashlib
import json
import os
from fractions import Fraction
from pathlib import Path
import subprocess
import sys

MEDIA = {".mp4", ".m4v", ".mov", ".webm", ".mkv"}
# What ffprobe calls a plain film container. A playlist or a concat script named .mp4 is refused.
CONTAINERS = {"mov,mp4,m4a,3gp,3g2,mj2", "matroska,webm"}
TIMEOUT = 900   # seconds for one ffmpeg or ffprobe call


class Mismatch(Exception):
    """The thing being checked does not match: exit 1."""


class Unusable(Exception):
    """The check could not run on these inputs: exit 2."""


def expect(ok, message):
    if not ok:
        raise Mismatch(message)


def usable(ok, message):
    if not ok:
        raise Unusable(message)


def integer(value, lo=0):
    return type(value) is int and value >= lo


def timeline(data, exclude):
    usable(isinstance(data, dict), "the edit table must be a JSON object")
    for key in ("fps", "frames", "size", "audio", "shots"):
        usable(key in data, f"the edit table lacks '{key}'")
    try:
        fps = Fraction(str(data["fps"]))
    except (ValueError, ZeroDivisionError):
        raise Unusable(f"fps {data['fps']!r} is not a number or a fraction such as 30000/1001")
    total, size = data["frames"], data["size"]
    usable(fps > 0 and integer(total, 1), "fps and the total frame count must be positive")
    usable(isinstance(size, list) and len(size) == 2 and all(integer(x, 1) for x in size),
           "size is [width, height] in pixels")
    usable(type(data["audio"]) is bool, "audio is true or false")
    usable(isinstance(data["shots"], list) and data["shots"], "the shot list is empty")
    pos, seen, queue, edges, prev = 0, set(), [], [], None
    for s in data["shots"]:
        usable(isinstance(s, dict) and all(k in s for k in ("shot", "timeline", "frames")),
               "every shot needs 'shot', 'timeline' and 'frames'")
        key, start, length = s["shot"], s["timeline"], s["frames"]
        usable(isinstance(key, str) and key and key.strip() == key, f"shot id {key!r} is not a plain text id")
        usable(integer(start) and integer(length), f"{key}: 'timeline' and 'frames' are whole numbers, zero or more")
        expect(key not in seen, f"shot id {key!r} appears twice")
        expect(start == pos and length >= 1,
               f"{key}: gap, overlap or empty cut. Expected start {pos}, got start {start}, length {length}")
        if key not in exclude:
            pts = sorted({pos + round((length - 1) * i / 4) for i in range(5)})
            queue.append({"shot": key, "start": pos, "end_exclusive": pos + length, "sample_frames": pts})
            if prev is not None and prev not in exclude:
                edges.append([pos - 1, pos])
        pos += length
        prev = key
        seen.add(key)
    expect(pos == total, f"the shots add up to {pos} frames, the edit table says {total}")
    usable(not exclude - seen, f"excluded shot ids that do not exist: {sorted(exclude - seen)}")
    return fps, {"total_shots": len(seen), "excluded": sorted(exclude), "target_count": len(queue),
                 "target_frames": sum(q["end_exclusive"] - q["start"] for q in queue),
                 "to_view": queue, "boundaries_to_view": edges, "visual_status": "not viewed"}


def media_path(path):
    try:
        path = path.resolve(strict=True)
    except OSError as error:
        raise Unusable(f"cannot open {path}: {error}")
    usable(path.is_file() and path.suffix.lower() in MEDIA, f"{path.name} is not a local video file")
    return str(path)


def run(*args, finding=False):
    """Runs ffmpeg or ffprobe. A failure means the file cannot be used (exit 2),
    except in the full decoding pass, where it is the thing being checked (exit 1)."""
    try:
        p = subprocess.run(args, capture_output=True, text=True, stdin=subprocess.DEVNULL, timeout=TIMEOUT)
    except subprocess.TimeoutExpired:
        raise Unusable(f"{args[0]} did not finish within {TIMEOUT} seconds")
    except OSError as error:
        raise Unusable(f"{args[0]} is not available: {error}")
    if p.returncode or p.stderr.strip():
        message = f"{args[0]} reported: {p.stderr.strip()[-500:]}"
        raise Mismatch(message) if finding else Unusable(message)
    return p.stdout


def container(src):
    """Refuses anything that is not a plain film file, whatever its name says."""
    try:
        name = json.loads(run("ffprobe", "-v", "error", "-protocol_whitelist", "file",
                              "-show_entries", "format=format_name", "-of", "json", src))["format"]["format_name"]
    except (KeyError, ValueError, TypeError):
        raise Unusable(f"{Path(src).name} cannot be read as a film")
    usable(name in CONTAINERS, f"{Path(src).name} is a '{name}' file, not a plain film container")


def probe(path, plan, fps):
    src = media_path(path)
    container(src)
    result = json.loads(run("ffprobe", "-v", "error", "-protocol_whitelist", "file",
                            "-show_entries", "stream=codec_type,width,height,avg_frame_rate,duration,time_base",
                            "-of", "json", src))
    video = [s for s in result["streams"] if s["codec_type"] == "video"]
    audio = [s for s in result["streams"] if s["codec_type"] == "audio"]
    expect(len(video) == 1 and len(audio) == int(plan["audio"]),
           f"unexpected streams: {len(video)} video, {len(audio)} audio")
    v = video[0]
    expect([v["width"], v["height"]] == plan["size"], f"size is {v['width']}x{v['height']}, expected {plan['size']}")
    try:
        rate = Fraction(v["avg_frame_rate"])
    except (ValueError, ZeroDivisionError):
        raise Mismatch(f"the file reports no usable frame rate ({v['avg_frame_rate']})")
    expect(rate == fps, f"average frame rate is {rate}, expected {fps}. Check that the file has a constant frame rate")
    frames = json.loads(run("ffprobe", "-v", "error", "-protocol_whitelist", "file",
                            "-select_streams", "v:0", "-show_entries", "frame=best_effort_timestamp",
                            "-of", "json", src))["frames"]
    expect(len(frames) == plan["frames"], f"the file has {len(frames)} frames, expected {plan['frames']}")
    tb = Fraction(v["time_base"])
    origin = int(frames[0]["best_effort_timestamp"])
    for i, frame in enumerate(frames):
        elapsed = int(frame["best_effort_timestamp"]) - origin
        expect(abs(elapsed * tb - i / fps) <= tb, f"frame time is off at F{i}")
    for track in video + audio:
        if "duration" in track:
            expect(abs(Fraction(track["duration"]) - len(frames) / fps) <= 1 / fps,
                   f"{track['codec_type']} length is more than one frame away from the target")
    run("ffmpeg", "-v", "error", "-xerror", "-protocol_whitelist", "file", "-i", src,
        "-map", "0:v:0", "-map", "0:a:0?", "-f", "null", "-", finding=True)
    return {"file": path.name, "decoded_video_frames": len(frames), "fps": str(fps),
            "size": plan["size"], "duration": float(len(frames) / fps), "audio_streams": len(audio),
            "listen_status": "not listened" if audio else "no audio"}


def stream_digest(path, kind):
    # Compares the packet data of one stream, not container metadata and not how it looks or sounds.
    src = media_path(path)
    container(src)
    value = run("ffmpeg", "-v", "error", "-protocol_whitelist", "file", "-i", src,
                "-map", "0:" + kind + ":0", "-c", "copy", "-f", "hash", "-hash", "sha256", "-").strip()
    usable(value.startswith("SHA256=") and value[7:] != hashlib.sha256(b"").hexdigest(),
           f"{path.name}: the {'audio' if kind == 'a' else 'video'} stream is empty or unreadable")
    return value


def layer_check(plan, folder, spec):
    try:
        from PIL import Image
    except ImportError:
        raise Unusable("the title-layer check needs Pillow (python3 -m pip install Pillow)")
    usable(isinstance(spec, dict) and all(k in spec for k in ("mode", "start", "end")),
           "every layer rule needs 'mode', 'start' and 'end'")
    mode, start, end = spec["mode"], spec["start"], spec["end"]
    usable(mode in ("blank", "present", "fixed"), f"unknown layer rule {mode!r}")
    usable(integer(start) and integer(end) and start < end <= plan["frames"], "layer range is outside the film")
    usable(mode != "fixed" or end - start > 1, "a fixed rule needs at least two frames")
    w, h = plan["size"]
    box = spec.get("box", [0, 0, w, h])
    usable(isinstance(box, list) and len(box) == 4 and all(integer(n) for n in box)
           and box[0] < box[2] <= w and box[1] < box[3] <= h, "box is [left, top, right, bottom] inside the frame")
    first, bad = None, []
    for i in range(start, end):
        try:
            im = Image.open(folder / f"{i:04d}.png")
        except Exception as error:   # missing, not an image, or an image Pillow refuses as too large
            raise Unusable(f"cannot read the layer frame F{i}: {error}")
        with im:
            usable(im.size == (w, h) and im.mode == "RGBA", f"layer frame F{i} is not a {w}x{h} RGBA image")
            crop = im.crop(tuple(box))
            visible = crop.getchannel("A").getbbox() is not None
            if mode == "fixed":
                pixels = crop.convert("RGBa").tobytes()
                if first is None:
                    first = pixels
                ok = visible and pixels == first
            else:
                ok = visible == (mode == "present")
            if not ok:
                bad.append(i)
    return dict(spec, checked=end - start, failed_frames=bad)


def found_so_far(report):
    """A failed run still names the mismatches it had already found."""
    return [f"found before the run failed: {e}" for e in report["errors"]]


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("plan", type=Path, help="the edit table as JSON")
    p.add_argument("--video", type=Path)
    p.add_argument("--layers", type=Path, help="folder of transparent title frames 0000.png, 0001.png ...")
    p.add_argument("--same-audio-as", type=Path)
    p.add_argument("--same-video-as", type=Path)
    p.add_argument("--queue-only", action="store_true")
    p.add_argument("--exclude", nargs="+", default=[], metavar="ID")
    p.add_argument("--out", type=Path, help="write the report to a new JSON file; an existing file is never replaced")
    a = p.parse_args()
    if a.exclude and not a.queue_only:
        p.error("--exclude is used together with --queue-only")
    if a.queue_only and any([a.video, a.layers, a.same_audio_as, a.same_video_as]):
        p.error("--queue-only reads no media")
    if not a.queue_only and not a.video:
        p.error("give --video or --queue-only")
    report = {"errors": [], "scope": "review queue only" if a.queue_only else "technical checks",
              "interval": "zero-based, start inclusive, end exclusive",
              "editorial_verdict": "not judged"}
    try:
        try:
            plan = json.loads(a.plan.read_text(encoding="utf-8-sig"))
        except (OSError, ValueError) as error:
            raise Unusable(f"cannot read the edit table {a.plan}: {error}")
        fps, rows = timeline(plan, set(a.exclude))
        report.update(rows)
        if not a.queue_only:
            rules = plan.get("layers", [])
            usable(isinstance(rules, list) and bool(rules) == bool(a.layers),
                   "give the 'layers' rules and the --layers folder together, or neither")
            report["media"] = probe(a.video, plan, fps)
            for kind, previous in [("a", a.same_audio_as), ("v", a.same_video_as)]:
                if previous is not None:
                    usable(not os.path.samefile(media_path(previous), media_path(a.video)), "a file cannot be compared with itself")
                    value = stream_digest(a.video, kind)
                    same = value == stream_digest(previous, kind)
                    report[kind + "_preserved"] = {"previous": previous.name, "same": same, "hash": value}
                    if not same:
                        report["errors"].append(f"the {'audio' if kind == 'a' else 'video'} stream data changed")
            report["layer_results"] = []
            for rule in rules:
                row = layer_check(plan, a.layers, rule)
                report["layer_results"].append(row)
                if row["failed_frames"]:
                    report["errors"].append(
                        f"{row['mode']} rule broken on {len(row['failed_frames'])} frames, first F{row['failed_frames'][0]}")
    except Mismatch as error:
        report["errors"].append(str(error))
    except Unusable as error:
        print(f"cannot run the check: {error}", *found_so_far(report), sep="\n", file=sys.stderr)
        return 2
    except Exception as error:   # anything unforeseen is a failed run, never the mismatch code
        print(f"cannot run the check ({type(error).__name__}): {str(error)[:300]}", *found_so_far(report), sep="\n", file=sys.stderr)
        return 2
    report["result"] = "mismatch" if report["errors"] else (
        "review queue written" if a.queue_only else "the named technical checks passed")
    body = json.dumps(report, ensure_ascii=False, indent=2)
    if a.out:
        try:
            with a.out.open("x", encoding="utf-8") as f:
                f.write(body + "\n")
        except OSError as error:
            print(f"cannot write {a.out}: {error}", *found_so_far(report), sep="\n", file=sys.stderr)
            return 2
        print(report["result"], *report["errors"], sep="\n")
    else:
        print(body)
    return int(bool(report["errors"]))


if __name__ == "__main__":
    sys.exit(main())
