# Edit precision standard

The working standard for a bounded image edit. It defines how specific an edit request must be before it runs and what the result must show to be accepted. It adds precision to the edit; it never widens its scope.

## 1. The edit ticket — required fields

| Field | Level of detail |
|---|---|
| Accepted asset | File and version being edited; it stays untouched |
| Edit type | Remove, replace, relight, recolor, retouch, extend canvas, or text repair — exactly one |
| Target region | Described by geometry: where in the frame, its bounds relative to named objects, what it touches |
| The change | One property, stated as the visible end state |
| Preserve list | Everything adjacent that must not change: identity, label, copy, layout, crop, color, grain |
| Authority | The original source reattached when the edit touches product, label, person, garment or approved copy |
| Method | Mask, named region, or layout tool for text; why that method |
| Proof | The comparison that will show the change happened and nothing else did |

If the ticket needs two edit types or two targets, it is two tickets run in sequence, each compared before the next.

## 2. Integration rules by edit type

| Edit | What makes it invisible |
|---|---|
| Remove | The revealed background continues its texture, lines and light gradient; no smeared patch, no repeated pattern; the removed object's shadow and reflection are gone too |
| Replace | The new object matches the scene's perspective, scale, key-light direction, shadow softness and color temperature, and casts a contact shadow where it touches a surface |
| Relight | Highlights, shadows and catchlights all move consistently with one new source; skin does not change color; the background responds if the source would reach it |
| Recolor | Only hue and saturation of the target change; fabric weave, folds, highlights and shadows keep their structure; neighbouring reflections of that color change too |
| Retouch | Texture survives: skin keeps fine variation, fabric keeps weave; remove the distraction, not the surface |
| Extend canvas | Perspective lines, horizon and light falloff continue; the new area is quieter than the subject |
| Text repair | Done as editable type in the approved font, size, tracking and color; never guessed by an image model |

The four matches that decide realism, in order: **light direction, edge quality, grain or sharpness, color temperature**. An inserted element that is sharper or cleaner than its surroundings reads as pasted even when everything else is right.

## 3. Writing the edit prompt

State, in this order: the target region, the single change as a visible end state, the preserve list, and the integration requirement.

```text
In the lower-left quarter, on the table to the left of the bottle: remove the white coffee cup
and its shadow. Continue the oak table grain and the soft window highlight across that area.
Keep the bottle, its label, its reflection on the table, the background shelf, the framing and
the overall color exactly as they are. The repaired area must match the surrounding sharpness
and grain.
```

Avoid "improve", "enhance" and "make it better": they authorize a redesign. Avoid restating the whole scene: description of unchanged areas invites the model to redraw them.

## 4. Acceptance checks

Compare the edit with the accepted asset by switching between them at 100% and at 200% on the target, and once more at the intended display size.

| Item | Accepted when |
|---|---|
| The change | The requested end state is present and complete |
| Outside the target | Switching between versions shows no movement, color shift or texture change outside the target region |
| Identity and copy | Product shape, label text, faces and approved copy match the authority source |
| Light | Shadows and highlights in the edited area agree with the scene's key direction |
| Edges | No halo, cut line, smear or soft patch at the boundary |
| Texture | Grain, sharpness and compression match the surroundings |
| Geometry | Straight lines stay straight through the edited area; scale and perspective are plausible |
| File | Dimensions, aspect ratio, color profile and alpha are unchanged unless the ticket asked otherwise |

A generative edit is not pixel-exact outside the target. If the proof requires untouched pixels, composite the edited region back onto the accepted asset through a mask and say that this was done.

## 5. From defect to revision

| Defect | Change |
|---|---|
| The whole image shifted | Narrow the target description; shorten the prompt; use a mask or composite the region back |
| Pasted look | Match sharpness and grain; add or soften the contact shadow; correct color temperature |
| Wrong light on the new element | Name the scene's key direction and softness in the prompt |
| Ghost of the removed object | Remove its shadow and reflection explicitly |
| Label or copy changed | Reattach the authority source and restore that region by composite; repair text in a layout tool |
| Second attempt worse | Return to the accepted asset, not the failed edit |
