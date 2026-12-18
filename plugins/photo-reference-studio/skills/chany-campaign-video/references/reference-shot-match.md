# Shot matching: observe, design, compare

The measuring method behind steps 1–7 of [reference-matched production](reference-matched-production.md). It answers one question at three points of the job: **is what is on screen the thing that was planned?**

| Comparison | Both sides | How close |
|---|---|---|
| Observing the reference | The reference alone | Every cut and every boundary is measured, for understanding |
| Our conti against the reference | Reference and our design | Cut for cut only when rights are held; otherwise passage by passage, as the [guard](reference-matched-production.md#guard-grammar-transfers-the-sequence-does-not) sets |
| Our stills and clips against our own conti | Both are ours | Always cut for cut: a generated clip that drops a planned move is a required fix |

Nothing in this document widens what may be taken from a reference. Where it says "match", read it through the guard's two cases.

## What a request keeps and what it redesigns

Open the reference the user already chose before looking for others. Check it against the client's official material and fix the viewer, how the product or service is used, the one thing to remember, and the expressions to avoid. When references are still being collected, rank them by how close the channel, situation, and customer are, and give each a source, a date, the passage actually watched, and the reason. A thumbnail is not evidence of blocking. A reference that would not open was not observed.

| What the user asks | Kept | Redesigned |
|---|---|---|
| "Match the composition, blocking, and camera" (구도·동선·무빙 다 맞춰) | Rights held: shot size, the path and timing of movement inside the frame, camera axis, transitions, and how light, focus, titles, and sound relate. Any other reference: the same things as measured ranges per passage, on scenes of our own | The client's own people, place, copy, and product. The reference's marks, graphics, and music are never carried over |
| "Change the props a little" (소품은 조금 바꿔) | Rights held: the prop's function, which hand holds it, its size and weight, the focus shift, and the shape and motion of a match cut. Any other reference: only the prop's function and how such a thing is handled, in a scene of our own | The prop's own form, colour, and pattern, and every later scene the prop leads into. On a reference without rights, swapping props on its run of scenes is not a redesign: the scenes and their order must also be ours |
| "Only the concept" (콘셉트만) | The feeling of the opening, how information is revealed, and the chosen principle such as repetition or reversal | Place, casting, blocking, colour, symbols, sound, and ending, each designed from this client's own evidence |

Keep one table with five columns: **observed / new design / actual result / allowed difference / still different**. When asked to compare, say first what is the same and where it departs. Permission to refer to a film and permission to use an asset from it are different permissions.

## Cuts and boundaries

These steps measure one film, or two films that may be paired cut by cut: our clip against our own conti, or our conti against a model film whose rights are held. For any other reference, steps 1–3 are observation of that film alone and step 5 is run passage by passage on the measured averages and ranges, never by pairing its cuts with ours.

1. Write source time, production time, and frame rate separately. Frame numbers start at 0 and every interval is start-inclusive, end-exclusive. Where the two sides may be paired and speed or aspect ratio differs, pair the same event and its frame position. For a vertical version, place the main action again; a centre crop that cuts off a hand or the product is not a conversion.
2. At the first, middle, and last frame of each cut, record where the anchor points sit (the eyes, both hands, the product's corners) as horizontal and vertical position and share of the frame. Keep screen left and right apart from the person's own left and right. Record where the subject enters, what it touches, when the hand lets go, and where it leaves.
3. Find a **fixed point in the background** to separate camera movement from subject movement. Estimate pan, tilt, push, pull, and rotation from how a window frame travels, how fast foreground and background move against each other, how the frame size changes, and the horizon. Mark an estimated lens or distance as an estimate. Also record the frame where focus shifts, the light direction, shadows, clothing and prop colours, the title margin, and the first note and its tail.
4. In the motion conti, show hold, start of movement, acceleration, contact, and stop as separate events. Check occlusion and camera position in 3D first, then compare separately what a blockout cannot verify: expression, hands, cloth, liquid. If only a background effect moves over a still picture, the subject's blocking is unverified.
5. Play the two sides that may be paired next to each other on a shared clock at normal speed, then slowly and frame by frame at the doubtful points. For each pair of neighbouring cuts, view the last frame and the next first frame in a row and check that no action repeats or disappears. After a conti revision, record the remaining differences and how many cuts changed.

A blockout check alone never grants a "matches" verdict.

### A camera that travels around a product with no actor

For furniture, keep the chair and the floor fixed and give the camera position and aim keyframes at the side, the corner, and the back. Confirm in continuous playback the relative position of the window frame and the chair legs, the moment the back of the chair is revealed, the change of speed, and occlusion. This is not the same shot as a product turning on a turntable. Without a photo of the back, do not settle how the backrest joins by guessing.

The drama owner's [Blender previz](../../ai-drama-production/references/blender-previz.md) accepts a scene with no people: an empty `"people": {}`, cuts with `"who": []`, and a `"focus"` or a camera `"look"` set to the product's floor coordinates. It holds one camera per cut, so it can confirm each position of the move, not the move itself. Animate and play the continuous move separately, and until it has been played the move stays unconfirmed.

## Stills and the model test

**One cut first.** For a person, pick the cut where expression, skin, hands, and a prop are all visible. For a product, the cut that shows silhouette, mark, material, and contact. For a service, the cut where a real action leads to its result. In a film without a face, the product original or the real service screen is the appearance anchor. An anchor that was already supplied is used as it is.

- **"It looks AI" (AI 티 난다)** is turned into the defect that is actually visible: skin texture, excess gloss, the same smile every time, eyes that do not agree, perfect symmetry, artificial edges, an impossible shadow. If matte metal shows a plastic reflection, match the original's roughness and side light. Adding a filter is not a fix.
- **Separate anchors.** The candidate with the best face and the candidate with the best composition are named separately. The approved face (eyes, jaw, age, hair), the product (proportion, label, colour), the direction of the room, and the pose are managed as different references. A cut without the lead, or with another person, does not get the lead's reference forced into it. Real labels, interface screens, and brand assets are composited from a usable original first.
- **Partial correction.** Narrow the region to change and write down what stays fixed. Check together: fingers, wrists, cut-off fingertips, the number of watches, crossed knees, which way an earphone faces, which hand holds the phone, patterns, the eyeline, and where the title really sits. When "the same pixels" is a condition, compare the area outside the patch against the original. Count candidates, accepted stills, and kept originals separately.
- **Action instruction.** Separate the starting pose, one main action, the end pose and hold, what does not move, and the camera path. "Open the curtain naturally" becomes "the hands already hold both edges; part them once and let go; the hands leave the frame, only the head turns; the window frame stays fixed". If the start image already shows the end pose, reconsider the direction first. Reverse playback is considered only when gravity, clothing, lettering, and mouth shapes survive it.
- **Model selection.** First confirm the named tool and what the current account supports: functions, resolution, length, start and end frames, multiple references, a silent option, price, and processing time. When the user asks for a survey of recent models, keep the official announcement and the menu that is actually available apart, each with its date. Past model pairings are examples of candidates, never a default; routing follows the shared [live model routing](../../chany-studio/references/latest-model-routing.md).
- **A fair comparison.** Same target cut, same input, composition, meaning, real title, and used range. Mark unavoidable differences in reference handling or resolution. Compare the order in which the hands rise, the gap to the lettering, identity as the head turns back, background wobble, and the length that can really be used. Write the knock-out reasons first, then recommend one of the survivors. If all fall short, present the nearest one together with what it misses. One cut does not predict the success rate of the whole film.
- **Conditions for scaling up.** Record whether the user chose the representative cut or whether a pre-approved conditional test was met. A test clip that can be used, the same background, and an edit card are not generated again. Automatic retry stays off. A failed item is listed, and it is retried only under the retry rule of the shared [media job ledger](../../chany-studio/references/media-job-ledger.md).

## The same method in other categories

- **Coffee machine ad.** A focus shift from hand to face becomes a shift from the cup to the spout. The real lever direction and the mark are fixed. The cup makes one sound when it is set down; if it moves after the hand lets go, the cut is redone.
- **Booking service.** No face anchor: the real screens and approved copy are fixed. The moment of the tap and the moment the completion screen appears are separate events. If "booking complete" appears during the processing animation, the cut fails. Use a test screen without personal data.
- **Space introduction.** On the approach from the entrance to the window, check the handle side of the door, the number of windows, the direction of sunlight, and that the path really connects. A facility that is absent from the client's only original is not shown as fact.
