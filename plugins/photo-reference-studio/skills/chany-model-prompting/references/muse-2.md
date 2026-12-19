# Meta Muse Video 2 and Muse Image 2 prompts

Read this when the chosen model is Meta's Muse Video 2 or Muse Image 2 (listed on Higgsfield as `muse_video_2_0` and `muse_image_2_0`). Both were released on 2026-12-16.

Checked 2026-12-19. Each statement below carries its source:

- **[Meta]** Meta's own documentation: the [video prompting guide](https://dev.meta.ai/docs/skills/muse-video-2-guide.md), the [Muse Image page](https://dev.meta.ai/docs/muse-image) and its [image prompting guide](https://dev.meta.ai/docs/skills/image-generation.md), linked from Meta's [announcement](https://research.meta.ai/blog/muse-video2-and-image2).
- **[host]** Higgsfield's [launch notes and test findings](https://higgsfield.ai/blog/muse-2-0-on-higgsfield) of 2026-12-16. These are one host's observations, not Meta's statements.
- **[catalog]** The live Higgsfield catalog read on the check date. Limits there are that host's and another host may differ.

Recheck before a paid run.

## Muse Video 2

### What it is and where it bends

- **[catalog]** Text, references, an edit of one clip, or an extension of one clip. 4–30 seconds, 720p, sound always on. Up to 20 image, 5 video and 5 audio references; reference videos are at least 4 seconds each and 30 seconds in total. Edit and extension each take exactly one video, and an extension returns only the new part.
- **[host]** Prompt up to 32,000 characters. Its tests name acting as the strongest point: lively line delivery, a voice that stays with its character, interview, tutorial, news and UGC formats, readable on-screen text. The same tests name action scenes and handling of objects as weak, with faces and bodies sometimes losing shape.
- **[Meta]** Fast motion and fast camera moves cost fine detail, props can vanish from hands, and damage can reset after a cut.
- 720p is the only resolution on the one host read. A delivery above that needs an upscale or a finishing step, decided before generation.

### Write the scene, not the adjectives

1. Say who and what is in the scene, where each stands, and where the light comes from. This is studio practice; **[Meta]** asks for explicit positions and actions for larger casts and as the fix for people lined up in a row.
2. **[Meta]** One idea per clip: a clear action or a short run of beats, with a long script spread over several clips. **[host]** Write actions as verbs in the order they happen.
3. **[host]** Show emotion through what the face and hands do. Naming the emotion tended to give stock acting in its tests.
4. Say where the camera stands and whose view it is (studio practice). **[Meta]** Give the camera a behavior that suits the action; a locked camera on a sprint rarely works.
5. **[host]** Skip quality buzzwords. Its notes list words such as "cinematic", "film grain", "50mm lens", "shallow depth of field", "studio lighting", "8K" and "muted palette" as making results look plastic. Describe the actual light, distance and surfaces instead.
6. **[Meta]** Describe what is there. Naming an unwanted thing can make it appear.
7. **[Meta]** Write only what is seen and heard. Notes such as "add a title later" or "trim this part" get rendered into the video.
8. **[host]** Short prompts gave more usable acting takes in free generation; matching a reference closely needs detail that maps one to one onto that reference. For video-to-video it advises staying under about 1,500 characters and saying what the source was shot on.
9. **[host]** The prompt's language becomes the spoken language, so write Korean lines for Korean speech.

### References

- **[Meta]** Refer to each input by its tag and say what it is for: the person from one image, the voice of one audio clip, the camera move of one video. In Meta's API the tags are `@Image1`, `@Video1`, `@Audio1`, counted from 1 per media type in attach order and case-sensitive. On a host, use the mention form that host shows and confirm the numbering there.
- **[Meta]** At a subject's first mention write a name with its tag, then use the name. A bare tag used as a noun works less well.
- **[Meta]** A multi-view sheet beats a single photo for a character and for a product, where single photos lose graphics, engravings and the back first. Images outweigh conflicting text, and a conflicting keyframe can override a sheet, so repair the images before the words.
- **[Meta]** A place image must be assigned as the setting of its shots, or it can turn up as a poster or a screen.
- **[Meta]** Keyframes get roles: the clip opens on one, ends on one, or reaches one at a stated time. Prompted states and times are guidance, not exact constraints.
- **[Meta]** Sheets and keyframes all count toward the 20-image limit. Plan for about ten or fewer distinct subjects when fine detail matters.
- **[Meta]** From a rough layout or a 3D blockout, call it a layout, ask for photorealism, and avoid words such as "render", "mannequin" or "placeholder", which bring mannequin-like people. For character accuracy, first turn the layout into a photoreal still with an image model.

### Speech, sound and text

- **[Meta]** Put each spoken line in quotation marks, name the speaker, and write each line once.
- **[Meta]** Characters may talk even with no dialogue written. Write "no speech" when silence is wanted. Write "no music" when no music is wanted; it is sometimes ignored, so when silence matters the audio is replaced in the edit.
- **[host]** Name the sounds the audience should hear and when they start.
- **[Meta]** A voice reference is bound to its speaker and exact line in one sentence. Leave out voice adjectives, which the model follows instead of the reference. Clips of about 10–12 seconds work best. Two similar voices blend: generate one speaker per clip and join.
- **[Meta]** On-screen words are written exactly, in quotes, with the surface they sit on and the reading order. Check them in the result and through motion. Remaining errors are fixed with a verified reference image or an overlay in the edit.

### Length, timing and long pieces

The two sources differ here, so plan from the more cautious one and test.

- **[Meta]** About 10 seconds is the best length for quality and prompt-following. One continuous action can run longer in a single take, but a detailed script in a long take loses shots, gains cuts and reorders events. A clip of 20 seconds or more can add a jump cut unless "one continuous shot, no cuts" is requested, and the result still needs checking.
- **[host]** Timecodes were followed to within about half a second in a single shot even at 30 seconds, and multi-shot clips are planned in blocks: 3–6 timed shots for 15 seconds and up to 17 for 30.
- **[Meta]** By target length: up to about 12 seconds, one take. About 13–29 seconds without dialogue, one take, not split into chunks. About 13–29 seconds with dialogue, and about 30 seconds, one take, then review and repair only the second half if needed. Over 30 seconds, a 20–30 second opening and then 8–10 second extensions.
- **[Meta]** For quick cuts with one reference per shot, about 16 shots in one request at roughly 1.5 seconds per shot is the guide's rule of thumb for that pacing, not a hard limit.

### Editing and extending

- **[Meta]** State an edit plainly. Stacked demands to preserve everything can return an unchanged copy. When a source video plus an image is read as "continue this", say that the video is to be restyled, not continued.
- **[Meta]** To keep the soundtrack through a visual-only edit, put one fixed sentence on its own last line of the prompt. The guide lists several accepted wordings, one of which is "Keep the audio from @Video1 unchanged." For full quality, put the original audio back onto the result in the edit.
- **[Meta]** A swap that looks pasted on (sharper or lit differently from the footage) is fixed by having an image model make one frame match the footage first, then animating from that.
- **[Meta]** When extending: plan the whole scene before the first clip, keep the ratio fixed, send the whole previous clip, and prefer fewer, longer extensions, since each handoff dulls the sound and shifts color slightly. Call the clip being extended "the previous video". Start with "Hard cut to" for a new shot or "Continue seamlessly" for the same one.
- **[Meta]** The guide also says to pass the character references again on every clip. **[host]** On Higgsfield an extension accepts only the previous video, by its launch notes; the catalog says only that an extension takes exactly one video, so check live whether images are accepted. Where they are not, consistency rests on that clip: end it on a clear view of the people who continue.
- **[Meta]** The extension result holds only the new footage. Join it to the prepared previous clip at the output size and frame rate, match the color standard before joining, and avoid a sound gap at the seam.

### From a 3D blockout

This is the route the studio's conti-to-previz work feeds ([blender-previz.md](../../ai-drama-production/references/blender-previz.md)). All of this section is **[Meta]**.

- Keep each previs piece to about 10 seconds or less and end it on a cut; the model follows the previs at first and drifts as the clip runs, timing first.
- Hold each shot for about 3 seconds or more. Very quick cuts are often skipped.
- Say what the previs is for (camera, positions and timing) and what each shape becomes, one name and one color per subject. Mark which way a shape faces.
- Use the prompt for what a blockout cannot carry: how people look, their expressions, the lines and the sound. Describe the action as the previs shows it, because the model tends to follow the prompt when the two disagree.
- Whatever has to stay identical across the pieces gets its own reference image. Generate with "no music" and add music to the joined edit.

### What to check in the result

1. Every line of dialogue present, spoken once, by the right speaker.
2. Faces, bodies and held props through the whole clip, most of all in action and after cuts.
3. Unwanted cuts, a reversed ending or a late breakdown in the second half of a long take.
4. On-screen words letter by letter, including while they move.
5. Unrequested speech or music.
6. Whether 720p is enough for the placement, or the planned upscale is still needed.

Takes differ. Judge a prompt on more than one take when tuning, and remember each take is a full paid generation. **[Meta]** Extra takes pay off most for motion transfer and for repairing the end of a long clip.

## Muse Image 2

### What it is

- **[Meta]** Generates from text, edits one image, or combines up to 10 input images. An edit changes what the prompt names and leaves the rest. Words that must appear in the picture go in quotes. Each request stands alone: to change the result again, send the edited image back with the next instruction.
- **[Meta]** Meta's API takes any ratio from 1:4 to 4:1 up to about 4.6 million pixels and returns 1–10 images. **[catalog]** Higgsfield offers 1k or 2k, a fixed list of ratios from 1:1 to 21:9 including 4:5, and up to 10 ordered input images.
- **[Meta]** The model cannot look anything up. A look, a person or a place that matters is attached as an image; a current fact such as an event title or a date is verified first and written into the prompt.

### References

- **[Meta]** Name each input by its tag in attach order (`@Image1`, `@Image2`, case-sensitive) and say what it is for. On a host, use the mention form that host shows.
- **[Meta]** For a style reference, name the qualities to carry over, such as linework, palette or paper texture. For a character reference, choose a view that shows the features the new scene needs.

### Realistic stills

Use this only for a photorealistic still or a video reference frame meant to look like footage of real people; keep a requested art style as it is. All **[Meta]** unless marked.

- Choose the photographic genre first, then viewpoint, distance, framing and light. Describe what those do to the picture instead of listing camera specifications.
- Show physical relationships: where people look, what touches what, how weight is carried, how the surroundings respond. A few contextual details are enough.
- Describe exposure before texture: where highlights lose detail and where shadows keep only broad shapes, on the people as well as the background.
- Do not make every surface equally sharp, bright and saturated. The guide says that asking for "realistic", long skin descriptions, grain and blur are not reliable fixes.
- Write connected paragraphs and keep light, scale, season and materials consistent.
- **[host]** State the light, the style and the concept. Without them its tests found flat, over-exposed, ad-like images, and short prompts were the model's weak point.

### Edits and size

- **[Meta]** Say what changes and ask to keep the framing. When the crop must be exact, crop the input first, request the cropped size, and keep the offset so the edit can be placed back on the original.
- **[Meta]** For a preferred ratio, describe it in the prompt; for a required one, set the size. **[catalog]** On Higgsfield choose the ratio from the list.
- **[host]** Its tests name faithful edits as the strength: one detail changed while face, light and composition stay, one region edited, a new angle on the same place or character, readable labels and correct object counts. When blending faces, give each face's share.
- **[Meta]** A first frame for Muse Video 2 is made at the video's ratio. Character sheets, places and first frames are cheaper to settle as images before any video run.
- **[Meta]** Requests are checked against Meta's content policy, and well-known people and studio characters are blocked.
- Studio rule: a refused prompt is not reworded to get around the policy. Use people, characters and images the user owns or may use.

## Not established on the check date

Whether the models are in preview or general release; any camera-control parameter, negative prompt or seed for Muse Video 2; lip-sync accuracy; and a resolution above 720p on any host. Prices differ by host and promotion and are read from the live quote.
