# Edit checks and same-moment comparison

Two local tools for the revision rounds of a campaign film: [check_edit.py](../scripts/check_edit.py) checks one rendered film against its edit table, and [compare.html](../assets/compare.html) lets the user switch between versions at the same playback time. Neither spends credits or sends anything outside the machine. What each result does and does not prove is set in [review evidence](review-evidence.md).

## What the script needs

`check_edit.py` runs on Python 3. Listing the frames to view uses the standard library only. Checking a real film needs local `ffmpeg` and `ffprobe`; checking a transparent title layer also needs Pillow. Sources are never overwritten, and `--out` refuses to replace an existing file.

Export the edit table from the existing edit instead of typing it again. It is a JSON object with these keys:

- `fps`: `30` or a fraction such as `"30000/1001"`. `size`: width and height in pixels. `frames`: the total frame count.
- `audio`: whether the file has an audio stream at all, narration or not.
- `shots`: every cut in order. `shot` is a text id that appears once (a reused clip gets a different id for each use), `timeline` is the zero-based start frame, `frames` is the length. With dissolves, split the output axis at the representative point and judge the dissolve itself by eye.
- `layers` (optional): rules for a transparent title layer, described below.

This four-second example, for a booking-service film, checks that the completion message never appears while the request is still processing:

```json
{
  "fps": "30",
  "size": [1080, 1920],
  "frames": 120,
  "audio": true,
  "shots": [
    {"shot": "tap", "timeline": 0, "frames": 36},
    {"shot": "wait", "timeline": 36, "frames": 24},
    {"shot": "result", "timeline": 60, "frames": 60}
  ],
  "layers": [
    {"mode": "blank", "start": 36, "end": 60},
    {"mode": "present", "start": 60, "end": 120, "box": [100, 900, 980, 1140]},
    {"mode": "fixed", "start": 66, "end": 114, "box": [100, 900, 980, 1020]}
  ]
}
```

- The layer is the same title layer that went into the output, exported alone as RGBA frames named `0000.png`, `0001.png` and so on by frame number. Only the frames inside the rules need to exist. Intervals are start-inclusive, end-exclusive. `box` is left, top, right, bottom in pixels with right and bottom excluded; without it the whole frame is checked.
- `blank`: nothing visible. `present`: at least one visible pixel. `fixed`: visible and identical on every frame, semi-transparent pixels included. When a second line appears, put the box around the first line only, and keep an intended fade out of a `fixed` range.
- Export **only the message under test**. A layer that also holds the legitimate "processing" text will fail `blank` for the wrong reason. If the app screen itself contains lettering, look at the real picture as well. When not one frame may show the message, check the whole forbidden range, not a sample.
- The layer check says nothing about what the words are, where they sit against the picture, or how the composite looks.

## Running it

`SKILL` is the folder of this skill's `SKILL.md`. The files compared are the client's local files.

```bash
python3 "$SKILL/scripts/check_edit.py" edit.json --queue-only --exclude tap --out review-queue.json
python3 "$SKILL/scripts/check_edit.py" edit.json --video v2.mp4 --layers titles --same-audio-as v1.mp4 --out title-fix-check.json
```

- `--queue-only` checks the edit table (missing, duplicated, overlapping, or empty cuts and the total) and writes the frames a person still has to view: five points per cut and each boundary. `--exclude` takes ids separated by spaces. A boundary is listed only when both neighbouring cuts are in scope, so skipping an excluded cut never invents a transition. The cut ends on the frame before `end_exclusive`. This output is a to-do list, not a completed review.
- With `--video`, the script assumes one constant-frame-rate video stream and at most one audio stream, and checks size, frame rate, frame count, frame times, stream length, and decoding. Variable frame rate or several tracks need a check made for that delivery format. Give the `layers` rules and `--layers` together, or neither.
- `--same-audio-as` is for a version where only titles changed and the audio was copied; `--same-video-as` is for a version where only the music changed and the picture was copied. They compare a hash of the compressed stream data. Re-encoding changes the hash even when the content is the same, and an equal hash proves neither sync nor that anyone listened. The speed of deliberately edited music is confirmed from beat spacing against the same range of the original track.
- Exit code 0: the named checks passed. 1: a check found a mismatch. 2: the check could not run (arguments, an edit table with a wrong format, a file that cannot be read as a plain film, missing `ffmpeg`, `ffprobe`, or Pillow, an output file that already exists). A film that opens but fails while decoding is a mismatch. When a run fails after a mismatch was already found, the mismatch is printed with the failure. The review list is where to look; it is not shot detection and not a verdict on faces, motion, or music.

## Same-moment comparison

Copy [compare.html](../assets/compare.html) into the folder that holds the versions and change three fields in its `project` object. Put no external script and no signed or authenticated URL in the page.

- `title`: the client, the film, and the version.
- `versions`: for each, the real local relative path, the button name, and what differs. It suits versions that share a picture and differ in music. Switching keeps the **playback time in seconds**; a version that fails to load or is refused does not reset it, and a shorter version shows its own end while the wanted time is kept for the next switch. `file` takes a relative path only; a value with a scheme, a host, or an absolute path is refused and no link is made for it.
- `moments`: seconds on the real output and what to judge there.

When the versions differ in length or in where an event falls, the same second is not the same event. Build a comparison that lists each version's own time for each event instead, so the page is not mistaken for a synchronised comparison.

When the page leaves the project, include the files at the permitted relative paths. Confirm that the newest and the earlier versions really open, and test switching during playback and while paused, the last seconds, a narrow screen, and the paths after extracting the archive.

The on-screen labels of the page are in Korean because the viewer is the user or the client; translate them in the copy when the viewer reads another language.
