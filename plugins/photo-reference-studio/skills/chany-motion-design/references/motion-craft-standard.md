# Motion craft standard

The working standard for advertising motion: kinetic typography, benefit diagrams, logo reveals and CTA cards. It defines how specific a motion packet must be before rendering and what the render must show to be accepted.

Numbers are professional starting values at 30 fps on a 1080×1920 canvas. An approved brand motion system, a delivery specification and the current platform requirements outrank them. Do not leave a value blank: choose one and note the reason when it departs from the starting value. Convert frame counts when the project runs at another frame rate.

## 1. The cue sheet — required fields per cue

A motion packet is not designed until every cue has these fields.

| Field | Level of detail |
|---|---|
| Cue ID and message job | Hook, proof, offer or CTA, and the one thing the viewer must take away |
| Exact copy | The approved string, character for character, with its line breaks |
| In, hold, out | Entry start frame, entry length, reading hold, exit length |
| Entry behavior | Property (position, scale, opacity, mask, tracking), distance or amount, direction, easing |
| Exit behavior | Same detail; exits are shorter than entries |
| Position and size | Region of the frame, type size in px, alignment, safe-zone clearance |
| Layer order | What it sits above and below; what it must never cover |
| Relation to audio | The word, beat or sound effect it lands on |
| Pass criterion | What is visible on the hold frame and at the first and last frame of the cue |

## 2. Timing

- **Entries:** 8–14 frames. Fast start, soft landing (ease-out). The text is fully legible within the first third of its time on screen.
- **Exits:** 6–10 frames, accelerating away (ease-in). An exit never outlasts its entry.
- **Stagger:** offset lines or words by 2–4 frames. More than five staggered elements reads as noise; group them.
- **Overshoot:** at most 5–8% past the resting value, settling within 4–6 frames. Use it on one element per cue, not all of them.
- **Reading hold:** Korean display copy reads at about 6–8 characters per second on a phone. Hold = characters ÷ 7, plus 0.4 s, and never under 0.8 s. Numbers, prices and brand names get an extra 0.3 s.
- **Hook text:** on screen within the first 0.5 s of the video and legible on the first frame a paused viewer would see.
- **CTA card:** 1.5–2.5 s of static hold after its entry finishes. Mandatory disclosures stay for the full duration their rule requires and at least as long as the CTA.
- **Sync:** land the end of an entry on the beat or the spoken word, not the start. Two to four hard sync points per 15 s is enough.
- **Rest:** leave at least 6–10 frames with nothing moving between cues so the viewer can reset.

## 3. Easing and motion language

Choose one easing family and keep it for the whole piece.

| Character | Entry curve | Use for |
|---|---|---|
| Crisp, confident | Strong ease-out (fast first quarter, long settle) | Tech, finance, premium |
| Soft, friendly | Gentle ease-in-out with slight overshoot | Lifestyle, food, education |
| Energetic | Very fast ease-out plus one overshoot | Sales events, youth brands |
| Calm, luxurious | Long ease-in-out, small distances, opacity-led | Beauty, hospitality |

Linear motion is for continuous drifts and counters only. Move things short distances: 40–120 px for text entries is enough; full-screen fly-ins belong to transitions. Animate at most two properties per element at once. One idea moves at a time: when a number counts up, nothing else animates.

## 4. Typography in motion

- **Sizes:** headline 90–140 px, supporting line 48–64 px, labels 36–44 px, disclosures no smaller than 28–32 px and never thinner than regular weight.
- **Lines:** a headline is one or two lines of 8–12 Korean characters each. Break at meaning boundaries, never inside a word or between a number and its unit.
- **Families:** one family with at most two weights, or two families with distinct roles. Emphasis uses weight or a single accent color, not both plus scale.
- **Contrast:** text over video needs a plate, a gradient or a 2–4 px outline; test over the brightest and darkest frames beneath it.
- **Exact text:** build copy as editable type, never as generated pixels. Check every glyph renders in the chosen font before animating; a missing glyph blocks the render.
- **Numbers:** tabular figures for counters so digits do not jitter; the final value holds for at least 0.8 s.

## 5. Layout and safe zones

Keep copy inside the placement's current safe area; confirm it through the platform adapter rather than from memory. As a starting assumption for vertical feeds leave the top 12–15%, the bottom 30–35% and 6% on each side clear of essential text. Text never covers the product's label, a face's eyes and mouth, or evidence the claim depends on. Align recurring elements to the same grid position across cues so the eye does not hunt.

## 6. Logo reveals and end cards

- A logo resolves in 12–20 frames and then holds static for at least 1 s. It ends at its approved lockup, clear space and color, with no distortion at any frame the viewer can pause on.
- Build the reveal from a property of the mark (its geometry, a stroke, its color) rather than a generic glow or particle burst.
- The end card contains at most three elements: logo, one line, one action. The action is the largest text after the logo.

## 7. Acceptance checks

Review the rendered file at normal speed on a phone-sized display, then frame by frame at each cue boundary.

| Item | Accepted when |
|---|---|
| Copy | Every string matches the approved version, including spacing, numbers and units |
| Legibility | Each cue can be read once, at normal speed, without pausing |
| First and last frame | Neither is blank, mid-transition or clipped |
| Hold frames | The paused hold frame of every cue is a complete, well-composed layout |
| Coverage | No text over product label, eyes, mouth, evidence or disclosures |
| Consistency | One easing family, consistent stagger, aligned positions |
| Sync | Planned sync points land within one frame of the audio event |
| Safety | No more than three flashes in any one second; no full-frame strobing |
| Sound-off | The message is complete with audio muted |
| Font | No fallback font, missing glyph or unintended line break |

## 8. From defect to revision

| Defect | Change |
|---|---|
| Cannot read in time | Lengthen the hold by the formula in section 2 or cut words; do not shrink the type |
| Feels busy | Remove one animated property per element; group staggered items |
| Feels cheap | Shorten distances, remove glow and bounce, keep one overshoot |
| Feels slow | Shorten entries to 8 frames and exits to 6; keep holds |
| Text fights the footage | Add a plate or move the text to the calmest region; re-check brightest and darkest frames |
| CTA missed | Make it the only moving element at its cue and extend the static hold |
