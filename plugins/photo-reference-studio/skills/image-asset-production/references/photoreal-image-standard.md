# Photoreal image standard

The working standard for photoreal stills: character masters, expression and pose sets, scene plates, keyframes for video, and commercial stills with people. It defines how specific an image brief and its prompt must be before generation, and what a finished image must show to be accepted.

Numbers are professional starting values. An approved project look, confirmed character references, a measured tone reference, and the live tool's actual capabilities outrank them. Do not leave a value blank: choose one, and note the reason when it departs from the starting value. Focal lengths are full-frame equivalents used to describe the intended look, not a guarantee of optical behavior from a generator.

## 1. The image brief — required fields

An image is not designed until every field is filled or marked "none".

| # | Field | Level of detail |
|---|---|---|
| 1 | Use | Where it appears, at what size, and what must be readable at that size |
| 2 | Canvas | Aspect ratio, pixel size requested, areas reserved for captions, UI or copy |
| 3 | Subject state | Pose, weight distribution, gaze target, expression intensity, what each visible hand does |
| 4 | Wardrobe state | Garment list with fabric, fit, closure state (buttoned, sleeves pushed up), accessories |
| 5 | Hair and grooming | Style, parting side, state (tied, damp, tucked behind ear), makeup level |
| 6 | Environment | Place, time of day, what sits in foreground, midground and background |
| 7 | Set dressing | The 3–6 objects that make the place believable and belong to this character |
| 8 | Camera | Height relative to the eyes, angle off the subject's front, distance, lens look |
| 9 | Depth of field | Deep, medium or shallow, and what must stay readable |
| 10 | Composition | Subject position in frame, eye line height, lead room, negative space, crop points |
| 11 | Key light | Source in the scene, clock direction, height, softness, color temperature |
| 12 | Fill and contrast | Key-to-fill ratio, where shadows fall, how dark they go |
| 13 | Separation | Rim or background light, its color and why it exists |
| 14 | Color | Palette roles (skin, wardrobe, environment, accent), saturation level |
| 15 | Texture | Skin, hair, fabric and prop surface behavior at this subject size |
| 16 | Reference roles | What each reference controls and must not control |
| 17 | Locks and proof | What must not change, and what will be compared to prove it |

## 2. Lighting patterns for faces

Name the pattern and the source. A pattern without a source in the scene reads as a studio composite.

| Pattern | Key position | What it does | Use for |
|---|---|---|---|
| Loop | 10 or 2 o'clock, about 35–45° high | Small nose shadow toward the cheek; natural, flattering | Default for dialogue stills and character masters |
| Rembrandt | 9:30 or 2:30, about 45° high | Triangle of light on the shadow-side cheek | Serious, conflicted, evening interiors |
| Butterfly | 12 o'clock, high | Symmetric shadow under the nose | Beauty, cosmetics, polished portraits |
| Clamshell | Butterfly plus a low fill from below | Very low contrast, luminous skin | Skincare, bright commercial faces |
| Split | 9 or 3 o'clock, eye height | Half the face in shadow | Secrets, confrontation; use sparingly |
| Broad | Key on the side of the face toward camera | Face looks wider, open | Friendly, approachable |
| Short | Key on the side of the face away from camera | Face looks slimmer, more depth | Drama default in three-quarter view |
| Back / rim only | Behind the subject | Silhouette with an edge of light | Reveals, entrances |

Contrast starting values (key to fill): 2:1 bright commercial and romantic comedy; 3:1–4:1 general drama; 6:1–8:1 night, secrets, thriller. Soft light comes from a large source close to the subject (a window, a bounced wall); hard light from a small or distant one (bare bulb, direct sun). State which.

Color temperature starting values: tungsten practicals 2700–3000K; warm late-afternoon sun 3000–3500K; mixed office light 4000–4500K; daylight through a window 5200–5600K; overcast or open shade 6500–7000K. Keep key and fill within about 1500K of each other inside one scene unless the mix is the point.

Every close-up needs a catchlight: one clear highlight in each eye, positioned on the same side as the key. Eyes without a catchlight look lifeless; several competing catchlights look artificial.

## 3. Camera and lens look

| Look | Approx. focal length | Result | Use for |
|---|---|---|---|
| Wide | 24–28mm | Deep space; faces stretch when close | Establishing the place, tight rooms |
| Environmental | 35mm | Person and surroundings read together | Full-body and knee-up, walk-and-talk |
| Natural | 50mm | Little distortion | Waist-up and chest-up |
| Portrait | 85mm | Background compresses and softens; even facial proportions | Close-ups, character masters |
| Long | 100–135mm | Background becomes large soft shapes | One person picked out of a crowd |
| Macro | 90–100mm macro | Surface detail, thin focus plane | Hands, product, texture inserts |

Camera height: eye level is neutral; 10–20 cm below the eyes strengthens; 15–30° above diminishes. A three-quarter angle (30–45° off the front) shows facial structure and gaze direction and is the default for narrative stills. Reserve the straight-on front view for sheets and direct address.

Depth of field in three words: **deep** (background text readable), **medium** (shapes clear, detail soft), **shallow** (color masses). Do not default every portrait to shallow; keep the background readable when it carries story or product information.

## 4. Composition

- **Eye line:** in a vertical 9:16 frame place the eyes 30–40% down from the top; in 16:9 about one third down. Headroom 6–10% of frame height.
- **Lead room:** leave more space on the side the subject looks toward; about 60/40.
- **Crop points:** crop at mid-thigh, waist, chest or shoulders. Never at joints (knees, wrists, ankles, elbows) or through fingers.
- **Layers:** give the frame a foreground element, the subject, and a background with its own light. A flat wall directly behind a subject looks like an ID photo.
- **Reserved areas:** mark caption, UI and copy zones first and keep faces, hands and product out of them.
- **Lines and frames:** use a doorway, window edge, shelf line or shoulder in the foreground to hold the eye on the subject.
- **Balance:** off-center subjects need a counterweight (a lamp, a window, a second figure) on the other side.

## 5. Realism at the surface

Specify texture at the scale the subject is actually shown. Pores requested on a face that fills 10% of the frame produce noise, not realism.

| Element | What real looks like | Common synthetic failure |
|---|---|---|
| Skin | Fine uneven texture on cheeks and nose, slight color variation (warmer cheeks, cooler under-eye), a soft sheen on forehead and nose bridge | Uniform airbrushed surface, identical highlights on both cheeks, waxy shine |
| Eyes | Moist lower lid line, a visible iris pattern, slightly different lid openings | Glassy over-bright irises, mirrored catchlights, white sclera without shading |
| Lips | Fine vertical lines, uneven edge, natural color | Sharp outlined edge, plastic gloss |
| Hair | Flyaways at the parting and hairline, strands crossing each other, a sheen band on the lit side | Helmet-like mass, repeated curl pattern, hair drawn across skin |
| Hands | Knuckle creases, visible tendons under effort, nails with a natural edge | Extra or fused fingers, boneless curves, identical finger lengths |
| Fabric | Weave or knit visible at close range, wrinkles at elbow, waist and where the body bends, seams and hems | Painted-on folds, fabric that ignores gravity, missing seams |
| Glass and metal | Reflections of the actual room and light sources | Generic studio reflections in an office scene |
| Environment | Signs of use: cables, scuffs, a half-finished drink, uneven stacks | Showroom emptiness, perfectly symmetric props |

Imperfection is evidence of a real place and a real person, but apply it by observation, not by formula. Do not add freckles, wrinkles or blemishes to every face. Preserve the subject's age, makeup and styling decisions.

## 6. Character master sets

A recurring character needs a master set before scene work. Build it in this order and accept each step before the next.

1. **Front portrait** — chest-up, neutral expression, loop lighting, plain mid-grey or simple real background, 85mm look. This is the identity master.
2. **Three-quarter left and right** — same light, same wardrobe. Check ear shape, nose bridge and jawline against the front.
3. **Profile** — one side. Check forehead-nose-chin line.
4. **Full body** — neutral stance, shows proportions, footwear and how the garment hangs.
5. **Expression set** — the 4–6 states the script actually needs (listening, doubtful, caught out, relieved), not a generic emotion wheel. Each derived from the front portrait.
6. **State variants** — only those the story requires (hair tied, jacket off, after rain).

Rules: derive every view from the accepted front portrait rather than generating views independently. Keep the original identity master unmodified and separate from scene derivatives. A generated profile or back view is an inferred design unless a real reference corroborates it. Lock wardrobe color values by naming them and comparing side by side, not by trusting the prompt.

## 7. Scene plates and keyframes

- **Scene master:** one wide view without people that fixes door, window, furniture and light source positions. Record where the key light comes from in the room.
- **Reverse angle:** derive only when a shot needs it. Compare landmark order, object count and light direction with the master; left and right swap on screen but not in the room.
- **Keyframe for video:** the first frame must already contain the correct relationship — who is on which side, where each person looks, what each hand holds. A video prompt cannot repair an impossible first frame.
- **Insert plates:** hands, screens and products as separate close stills with the same light direction as the scene.
- **Text and logos:** never rely on generated text. Leave a clean, correctly lit area and composite approved artwork.

## 8. Prompt architecture

Write nine blocks in a fixed order, one to three sentences each. Use the same order across a project so a revision can name the block it changed.

`Format → Reference roles → Subject state → Environment → Camera → Composition → Light → Texture → Keep`

Rules that decide the result:

1. Write what is visible. "Elegant" is not visible; "matte walnut desk, brass lamp, a long rectangle of window light across the desk" is.
2. Do not re-describe what a reference controls. If a face reference is attached, describe only this image's expression, hair state and wardrobe state. Conflicting description changes the face.
3. Name the gaze target for every person and the action of every visible hand. For a held object, state how it is held (against the chest with both hands, tucked under one arm) in both the subject-state block and the keep block; trial generations dropped a grip that was stated only once.
4. Describe an expression by the state of each facial part, not by an emotion name or a prohibition: eyes at their normal size, brows still, lips closed or parted two to three millimeters, head level. "Not surprised" and "natural" are not followed reliably.
5. In an over-the-shoulder frame, state how much of the foreground person is visible: shoulder and back of the head only, out of focus, face not visible.
6. State the light as source, direction, height, softness and color — in that order.
7. Replace quality adjectives ("masterpiece, ultra detailed, cinematic") with a lens look and a light.
8. Prefer the positive instruction ("eyes on the document in her left hand") over the prohibition ("not looking at camera"). Add a prohibition only for a defect that has actually recurred.
9. Keep the "Keep" block to two to four items. A long lock list dilutes all of them.

### Worked example — character identity master

An invented example for explanation, not a generated result.

```text
[Format] Photorealistic studio portrait, vertical 4:5, chest-up, single woman.

[Reference roles] None — this image becomes the identity master.

[Subject state] A woman in her early thirties, shoulders squared to camera, head turned
about 10 degrees to her left, eyes to the lens, calm closed-mouth expression with relaxed brows.
Both arms down, hands out of frame.

[Wardrobe and hair] Charcoal wool blazer, one button closed, over a cream crew-neck knit.
Shoulder-length dark hair tucked behind her right ear, parting slightly left of center, a few
loose strands at the temples. Light natural makeup.

[Environment] Plain mid-grey seamless backdrop, about two meters behind her, slightly darker
at the edges.

[Camera] Camera at eye level, straight on, portrait 85mm look, medium depth — the tucked ear and hair
edge still in focus.

[Composition] Eyes one third down from the top, head centered, about 8% headroom,
frame cropped at mid-chest.

[Light] Loop lighting: one large soft source from her upper left (10 o'clock, about 40 degrees
high), neutral daylight around 5400K. Soft white fill from the right, roughly 2.5:1 contrast.
One clear catchlight in each eye at upper left. No rim light.

[Texture] Natural skin with fine texture on cheeks and nose bridge, slight warmth in the cheeks,
a soft sheen on the forehead. Individual strands visible at the hairline. Wool weave and the
knit's ribbed collar readable.

[Keep] Neutral expression. Symmetric framing. No jewelry. No text.
```

### Worked example — scene keyframe derived from masters

```text
[Format] Photorealistic film still, vertical 9:16, waist-up two-shot.

[Reference roles] @character_A master: face, hair and build only. @character_B master: face and
build only. @wardrobe_A_v2: A's jacket and blouse. @scene_master_office: room layout, furniture
and window position. Ignore the poses and backgrounds of the character sheets.

[Subject state] A stands screen-right holding a tablet against her chest with both hands and
looks down at a closed cardboard box on the table. B stands screen-left with both hands flat on
the box flaps, looking at the box. Neither smiles. They are about one meter apart, bodies angled
toward each other.

[Environment] Small stockroom office, late afternoon. Foreground: the table edge and box.
Midground: A and B. Background: metal shelves with stacked boxes, a window on the left wall.
Set dressing: a tape dispenser, a clipboard, two open shipping cartons, a desk lamp on the shelf.

[Camera] Camera at chest height, square to the table, natural 50mm look, medium depth — shelf
boxes soft but countable.

[Composition] Both faces in three-quarter view, eyes about 35% down from the top. The box sits
at the lower center, above the bottom third reserved for captions.

[Light] Window daylight from the left wall as key: large, soft, about 5000K, reaching A's face
from her upper left. Shadow side about 3:1. The shelf lamp adds a small warm rim on A's hair.
Both faces lit by the same window; B is slightly closer to it and a little brighter.

[Texture] Natural skin at this size — no exaggerated pores. Wool weave readable at
the shoulders. Creased cardboard, matte table surface with light scuffs.

[Keep] A screen-right, B screen-left. Box closed. Tablet in A's hands. No text or logos.
```

## 9. Acceptance checks

Inspect at the intended display size and at face size. Mark each item accepted, revision needed, or unverified.

| Item | Accepted when |
|---|---|
| Identity | Side by side with the master, eye shape and spacing, nose, mouth, jaw and ears match; a stranger would say it is the same person |
| Gaze | Eyes point at the specified target; both eyes converge on the same point |
| Hands | Correct finger count and plausible joints on every visible hand; the grip matches the object |
| Wardrobe | Garments, colors, closures and accessories match the state version |
| Light | Shadows, highlights and catchlights agree with one key direction; the source is plausible in the scene |
| Skin | Texture appropriate to subject size; no waxy sheen, no uniform airbrushing, no invented blemishes |
| Edges | No halos, smears or melted boundaries between hair, shoulders and background |
| Geometry | Straight lines in architecture and furniture are straight; object counts match the brief |
| Composition | Eye line, crop points and reserved areas are as specified |
| Text | No stray generated text; areas reserved for composited artwork are clean |
| Set continuity | Compared with the scene master, landmarks and light direction agree |

A still cannot prove motion behavior, lip sync or temporal stability. Report those as untested.

## 10. From defect to revision

Change one block per revision and state target, change, preserve and proof.

| Defect | Block to change | Direction |
|---|---|---|
| Face drifted | Reference roles | Remove facial description; reattach the original identity master; reduce simultaneous changes |
| Looking at camera | Subject state | Name the gaze target as a visible object or person |
| Default smile | Subject state | State mouth and brow position; say the scene has no smile |
| Exaggerated expression | Subject state | Replace the emotion word with per-part states and sizes; if it recurs, attach an expression reference |
| Object held the wrong way | Subject state, Keep | State the grip in both blocks with the same words |
| Foreground person's face intrudes | Composition | Limit the foreground to shoulder and back of head, out of focus |
| Waxy skin | Texture, Light | Specify fine texture at this size; make the key larger and softer; lower fill |
| Flat face | Light | Move the key to 10 or 2 o'clock, raise contrast one step |
| ID-photo look | Camera, Composition, Environment | Three-quarter angle; add a foreground element and background depth |
| Wrong wardrobe detail | Wardrobe, Reference roles | Attach the wardrobe reference with a single role; name closure state |
| Bad hands | Subject state | Give each hand one simple action; if it recurs, change the crop so hands are out or resting |
| Empty showroom set | Environment | Name three to six used objects that belong to the character |
| Light differs from the scene | Light | Reuse the scene's exact light sentence |

If the same defect appears twice, stop adding sentences. Change the composition, simplify the pose, or return to the last accepted master.
