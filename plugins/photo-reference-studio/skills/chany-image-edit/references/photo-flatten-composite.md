# Photo flatten and composite

Use this branch when several real photos must become one picture and the objects carry lettering, labels, or countable units that must survive: a vehicle plus stacked goods, a signboard plus a storefront, boxed products in a warehouse. Typical complaints that route here: "it looks distorted", "the horizon is off", "the two photos were shot from different angles", "the background is crooked", "it feels cramped", "the label text broke", "the composite looks pasted on".

This is a deterministic-first route. Geometry and object pixels are handled by scripts; the image model draws only the background, contact shadows, and broad lighting. `chany-image-edit` stays the owner; paid generation, cost approval, and recovery follow `chany-media-production-loop` and the shared image model default.

The order of the rules below is the order in which one job was corrected, one complaint at a time: the objects stand at different angles → both photos are distorted → match the lighting on the second object too → is the perspective right → the background building is still crooked → the cab got narrower → the frame feels cramped. Treat that list as the trap list.

## Five rules

1. **Never let an image model redraw an object that carries lettering or a label.** Keep the original pixels and take only background, shadow, and broad brightness from the model. In the field job a whole-image edit turned a printed product name into misspelled nonsense and erased a second word entirely.
2. **Flattening makes exactly one plane correct.** Whatever sits in front of or behind that plane must be fixed separately. A protruding cab came out too narrow; the ceiling and pillars behind stayed slanted.
3. **Do not join two photos taken from different camera heights as they are.** An object shot from above shows its top face and back rows, which contradicts an eye-level background. Choose one of the two options in "Matching camera height".
4. **Redraw the background instead of repairing it.** Put only the objects on a gray canvas, have the model draw the scene around them, then paste the original objects back. Add breathing room in this same step.
5. **Open the review images yourself.** Zoomed labels, the grid, the position offset, and anything that must be round. Record what was seen and what was not seen.

## Steps

The scripts live in this skill's `scripts/` directory; each file starts with its usage. They need Python with Pillow and NumPy. Work on copies and write every version to a new file.

| Step | Do | Tool | Pass when |
|---|---|---|---|
| 1 | Copy the originals. Write down the target composition in words: camera height, frontal or angled, margins, which faces are visible | by eye | horizon height and visible faces are written |
| 2 | Cut out each object | the host's background-removal tool | edges and back rows are clean on both a light and a dark (or magenta) backdrop |
| 3 | Mark the four corners of each object's reference plane and flatten it | `rectify.py --corners "..." --ratio W:H --mask cutout_mask.png` (the mask is moved with the photo) | the plane's top and bottom edges are horizontal; paired ground lines differ by 5 px or less |
| 4 | Widen the part that is nearer than the reference plane | measure something round, then `stretch_region.py --factor height/width` | the wheel is round and no seam shows |
| 5 | Match camera height | table below | no mix of objects that show their top face and objects that do not |
| 6 | Compute size and ground line, then place on a gray canvas | pixels per metre gives the distance ratio; `place.py` | margins above, left, right, and in the foreground; objects sit low-centre |
| 7 | Draw the background and contact shadows | image model with `canvas.jpg` as the only reference and **no mask** | pillars vertical, horizontals level, objects moved by 0 px |
| 8 | Paste the originals back and apply lighting | `paste_back.py` (`keep` = as is, `relight` = broad brightness only) | exit code 0 with "position offset 0,0" and a single-digit "model changed the object" value. Exit code 1 means the model moved the objects and nothing was saved: regenerate the background |
| 9 | Review | `check.py final.png review_dir --zoom region` and open the files | label text equals the original, unit count is right, grid lines agree |
| 10 | Deliver one labelled comparison | target example, previous version, new version in one image | version, numbers, and unseen items are recorded |

```bash
python3 <skill-dir>/scripts/rectify.py input.jpg flat.png --corners "x,y x,y x,y x,y" --ratio 9.6:2.6 --mask input_mask.png
python3 <skill-dir>/scripts/stretch_region.py flat.png stretched.png --keep-from 645 --blend 85 --factor 1.14
python3 <skill-dir>/scripts/place.py work/place --canvas 2880x1920 --layer a.png:a_mask.png:135:390:keep --layer b.png:b_mask.png:615:1003:relight
python3 <skill-dir>/scripts/paste_back.py work/place generated.png final.png
python3 <skill-dir>/scripts/check.py final.png work/review --zoom 600,900,1400,1300
```

## Matching camera height

A face that looks straight at the camera (a box front, a vehicle side) keeps its shape at any camera height. What changes is whether the top face and the back rows are visible.

| Option | What it does | Gain | Cost |
|---|---|---|---|
| Eye-level standard angle | Remove the top face and back rows of the object shot from above; the model tidies the top edge | frontal eye-level picture with no distortion | back rows are hidden, so fewer units are visible. Tell the user this before delivery |
| High angle | Have the model redraw the background scene from the higher viewpoint | original objects untouched, every unit visible | the composition looks down more than the target; check that logos and decals survived |

Sizing: two objects standing on the same floor have a pixels-per-metre ratio equal to their camera-distance ratio. If one measures 155 px/m and the other 276 px/m, the second stands at 0.56 times the distance. Place the nearer object's ground line lower in the frame.

## Using the image model

- Select the model under the shared image model selection contract and name the model explicitly in the request.
- **Background:** give the gray canvas as the only reference. In the field job, four requests that also carried a mask or an extra location photo all failed; the two requests without a mask succeeded and left the objects exactly in place. Treat this as one job's observation and re-test on the current model.
- **Background prompt skeleton:** replace the gray background with the interior of the named place; eye-level frontal view, level camera, one-point perspective; every vertical line vertical, ceiling beams and pipes parallel to the frame; no keystone, tilt, or lens distortion; describe the place; keep the objects' position, size, and labels unchanged and add only a soft contact shadow under the wheels and bases; describe the light.
- **A masked partial edit barely changes lighting.** The mean difference stayed at 2 to 3. Have the model draw the whole scene, then move only the broad brightness with `paste_back.py`.
- **Scope of a redraw:** one named defect per redraw. If the same defect appears twice, stop rewriting the prompt and go back to flattening or placement.

## Record and limits

Record per version: the complaint, the cause, what changed, the numbers (corner coordinates, stretch factor, positions), cost, what was checked, what was not checked, and the state (awaiting judgement or accepted). These scripts do not judge realism, legal use of the photos, or claim accuracy; label and count checks are done by opening the review images. Delivery and publication stay with their owners.
