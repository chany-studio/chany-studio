# Midjourney V9 image prompts

Read this when the chosen model is Midjourney V9 and the output is a still image. For moving one Midjourney image, read [midjourney-video.md](../../ai-drama-production/references/midjourney-video.md). Midjourney runs in the user's own account: this plugin writes the prompt and the checks, and the user runs it.

Checked 2026-12-19 against Midjourney's own documentation: [Version](https://docs.midjourney.com/hc/en-us/articles/32199405667853-Version), [Prompt Basics](https://docs.midjourney.com/hc/en-us/articles/32023408776205-Prompt-Basics), [Edit Model](https://docs.midjourney.com/hc/en-us/articles/48495453462797-Edit-Model), [GPU Speed](https://docs.midjourney.com/hc/en-us/articles/32016412137741-GPU-Speed-Fast-Relax-Turbo), and the Parameter List, Style Reference, Text Generation and Resolution pages on the same site. Versions, parameters and costs change; when the account behaves differently from this page, the account is right. Items marked *not found* had no statement on those pages on that date and are not to be presented as facts.

## What V9 is

- V9 became the default version on 2026-12-09. V8.2 was the default until the day before. A version is chosen with `--v` followed by the version number, or in the Version setting; an account whose setting names another version keeps using that one, so confirm the version before writing.
- The documentation describes V9 as following the prompt more closely than earlier versions, rendering text more reliably including longer passages, showing small objects and fine textures more clearly, and being more inventive, so that a simple prompt can become a full scene.
- Prompt length: text beyond 1,024 characters was shortened and reworded in V8.x; in V9 the limit is 4,096 characters.
- Niji is separate. Niji 8 was released on 2026-11-24 and is not a V9 mode.

## What this changes in how to write

1. **Describe the picture, not the task.** Midjourney's own advice is to describe the desired image rather than give instructions on how to make it, and to say what should be seen rather than what should not.
2. **Write whole sentences when relationships matter.** Because V9 follows the prompt more closely and accepts four times the length, use sentences for who is where, what touches what, and where the light comes from. A keyword pile no longer needs to be short to survive, but length is not a goal: every clause should be something to see.
3. **Say what must be in the frame.** V9 fills in a simple prompt with its own scene. For advertising, where the frame is planned, name the subject, the setting, the empty area for copy, and what is absent by describing the surface as plain or empty.
4. **Cover the seven things Midjourney lists** when they matter to the brief: subject, medium, environment, lighting, color, mood, composition. Leave one out on purpose to let the model choose it.
5. **Text in the picture goes in double quotation marks.** Single quotes and apostrophes do not mark text. The documentation says text works best in the standard Latin alphabet and suggests Raw or a lower stylize value when text comes out wrong. Korean copy, prices and legal lines are set in layout afterwards, not generated.
6. **Keep the prompt short next to a style reference.** With a style reference the documentation advises simple text that names the content, not the style.

## Parameters in V9

Statuses are from the V9 column of the Version page's compatibility chart and the parameter pages, read 2026-12-19.

| Use | Parameter | V9 |
| --- | --- | --- |
| Aspect ratio | `--ar` | supported; up to 14:1, or 4:1 for HD images |
| Stylization | `--stylize` / `--s` | supported; the Stylize page gives default 100 and range 0–1000 for the latest versions |
| Variety | `--chaos`, `--weird`, `--exp` | supported; V9-specific ranges *not found* |
| Less house style | `--raw` | supported |
| Exclusion | `--no` | supported; prefer describing what is there |
| Repeatability | `--seed` | supported, described as "99% identical" |
| Patterns | `--tile`, and new in V9 `--tile x`, `--tile y` | supported; one-direction tiling is new |
| More reasoning | `--thinking` | new in V9; the GPU Speed page lists a standard prompt at about 2.5 GPU minutes with Thinking against about 1 without |
| Higher resolution | `--hd` | supported; an HD prompt makes four images at about 2 GPU minutes |
| Cheap exploration | `--draft` | supported; listed at about 0.5 GPU minutes per prompt |
| Speed | `--fast`, `--relax` | supported; Turbo is not available in V9 |
| Keep a person, product or object | Edit images ("Edit with prompt"), up to four per prompt | supported in V8.x and V9 through the Edit Model, which replaces Omni Reference and Character Reference |
| Image prompt | image attached for inspiration, `--iw` | supported |
| Style reference | `--sref`, style codes, `--sw` | supported; `--sw` 0–1000, default 100, not combined with moodboards; `--sv` in V9 *not found* |
| Personal taste | `--p` / `--profile`, moodboards | supported |

Not available in V9, so never written into a V9 prompt:

- `--oref` and `--ow` (Omni Reference). The documentation says the Edit Model replaces it in V8.x and V9.
- `::` multi-prompt weights. The chart marks Multi-Prompting as not supported in V7, V8.x or V9.
- `--q` / `--quality`. The Quality page limits it to version 7 and earlier.
- `--turbo`.
- `--cref` and `--cw`: *not found* for V9; the Edit Model page says it replaces character reference. Treat as unavailable.

Permutation braces `{}` and `--style raw` are *not found* for V9: do not rely on them.

## References, editing and upscaling

- **Keeping a person or object.** There is no Omni Reference in V9; the Edit Model takes its place. Attach up to four images as Edit images ("Edit with prompt") to make a new picture that carries that person, product or object, or open an image already made and describe the change. The Edit Model page says it works with versions 8.X and 9 and accepts instructions as well as descriptions; for a change to an existing image, describe the change, not the whole scene. When features of two characters mix, it suggests combining them into one Edit image. The ratio follows the first Edit image unless `--ar` is given. Edits on V9 images run on the V8.2 Edit Model, which the Version page says was updated with V9 to hold faces and characters better between scenes. The Edit Model does not work with `--tile` and its results cannot be remixed.
- **Look.** Use a style reference or a style code for the look, an image prompt for composition or content inspiration, and personalization or a moodboard for a house taste. One job each: do not ask one image to carry identity, style and layout at once.
- **Upscale.** The 4K upscaler replaced Subtle and Creative. It takes standard images up four times and HD images up two times, both to 4096 px, at about 2.5 GPU minutes on the chart.
- **Live preview.** The preview beside the prompt bar is new for V9, is not an exact match for the result, and does not work with attached images or seeds.

## A working order

```text
[Subject and what it is doing, with the one detail that must be right].
[Where it is, and what surrounds it]. [Where the light comes from and how hard it is].
[Framing: distance, angle, where the subject sits, which area stays empty].
[Medium and finish: photograph, illustration, material, color limits].
--ar 4:5 --raw --s 100
```

- Put the parameters once, at the end, after the last sentence.
- Start with `--raw` and a moderate stylize for product and commercial frames, where the brief already carries the look; raise stylize or drop `--raw` when the brief asks Midjourney for its own taste.
- Explore with `--draft`, then rerun the chosen direction at full quality or with `--hd`. Add `--thinking` when the scene has many stated relationships and a normal run misses them; it costs more, so it is not a default.
- For a set that must match, fix the seed and the style reference, and change one phrase per variant.

## Advertising use in this studio

- An Edit image can carry a real product into a new picture, but treat it as redrawn (a studio caution, not a documented statement): exact shape, label text and logo are not guaranteed. Use V9 for concept frames, mood, backgrounds, styleframes, textures and patterns, and for a product picture only when the output is checked against the real product. Where the label or logo must be exact, the real product comes in through the studio's product routes and compositing, and is inspected on the actual output.
- A reference image or style code built from another creator's work follows the studio's [reference rules](../../chany-studio/references/reference-led-design.md): the grammar of a look may be learned, a specific work is not copied.
- A real person's likeness needs that person's consent. Generated words on packaging or signs are checked letter by letter or replaced in layout.
- The result is the user's to run and pay for in their account. State the expected GPU cost class in plain words (draft, standard, HD, thinking, 4K upscale) and do not quote a price.

## What to check in the result

1. Is the stated subject there, once, with the detail that had to be right?
2. Is the empty area for copy actually empty and in the planned place at the delivery ratio?
3. If text was requested, is every letter right? If not, plan to set it in layout.
4. Did the model add scene elements nobody asked for? Name what should be there, or lower stylize.
5. Across a set, do light direction, color and finish match?

## Not established on the check date

A V9 Niji mode, sub-versions such as 9.1, a V9-specific video model, and V9-specific ranges for `--chaos`, `--weird` and `--sv` were not found in the documentation. GPU minutes are the documentation's figures; what they cost in money depends on the plan. The Version 9 announcement post could not be read on that date; nothing here rests on it.
