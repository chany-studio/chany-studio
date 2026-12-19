---
name: chany-model-prompting
description: Write, audit and repair the prompt for one named generation model once that model is chosen - Midjourney V9 images (미드저니 프롬프트, 미드저니 V9), Meta Muse Video 2 and Muse Image 2 (Muse 2 프롬프트, 뮤즈 프롬프트). Use when the user asks for a prompt, or the repair of a prompt, for one of these models, or asks why its result ignores the prompt; not for choosing the model, creative direction, making the image or video, or running a paid generation.
---

# Chany Model Prompting

Turn an approved direction into the prompt one specific model reads well, with its settings and the checks for the result. Each model has its own grammar: a parameter that works in one is ignored or rejected in another, and wording that helps one makes another look artificial.

Every user-facing turn follows the shared [beginner experience contract](../chany-studio/references/beginner-experience.md): quick start by default, plain Korean without internal field names, and one confirmation card before any paid generation.

## What this skill owns and what it does not

- It owns the prompt text, the parameter line or settings, the role wording for each reference, and a short list of what to look at in the result.
- Which model to use is decided before this skill, per asset or per shot, under [image model selection](../chany-studio/references/image-generation-runtime.md) and [live model routing](../chany-studio/references/latest-model-routing.md). There is no fixed default model. If the user names a model, that model is the choice; if none is named and none is selected, return to selection instead of guessing.
- The concept, look and copy come from the approved brief or from `chany-creative-direction`. Do not invent a new concept here.
- Shot design, acting and continuity for narrative film belong to `ai-drama-production`. Paid runs, job records and retries belong to `chany-media-production-loop`.
- Reference use follows the studio's [reference rules](../chany-studio/references/reference-led-design.md). A style or image reference built from someone else's work is governed by those rules whatever the model's feature is called.

## Model guides

| Model | Read | Where it runs |
| --- | --- | --- |
| Midjourney V9 images | [references/midjourney-v9.md](references/midjourney-v9.md) | the user's own Midjourney account; this plugin has no Midjourney connection |
| Midjourney video from one image | [midjourney-video.md](../ai-drama-production/references/midjourney-video.md) | the user's own Midjourney account |
| Meta Muse Video 2 and Muse Image 2 | [references/muse-2.md](references/muse-2.md) | a connected host that lists them, checked live |
| Seedance 2.5, Nano Banana 2.1 | [field-model-prompts.md](../ai-drama-production/references/field-model-prompts.md), written for those versions; for a newer version recheck its vendor guide | a connected host, checked live |
| Any other model | the vendor's current official prompt guide, read at the time of the request | as the live catalog shows |

For a model without a guide here, read the vendor's own current guide before writing, say which page and date the wording rests on, and never carry one model's parameters into another.

## Workflow

1. **Fix the model and version.** Use the name and version the account or host shows now. "미드저니" without a version means the account's current default, which the user's settings can override. State the version the prompt is written for.
2. **Collect what the prompt must carry.** The approved direction; the subject and what must stay exact; each reference with one role (identity, product, place, style, motion, voice); ratio and placement; any words that must appear in the picture; length and sound for video. Ask only for what is missing and changes the prompt.
3. **Read the model guide,** including its check date. If the guide is older than the account's current behavior, the account wins: say what differed.
4. **Write the prompt** in the order and style that guide gives. Describe what should be seen and heard. Leave out production notes, other models' syntax, and quality buzzwords the guide warns against.
5. **Return one answer:** the prompt in a code block; the parameter line or settings; one plain sentence per choice that is not obvious; three to five things to check in the result; and what could not be verified. For a second variant, change one thing and say which.
6. **Hand off.** For Midjourney the user pastes and runs the prompt, and this skill does not claim a generation happened. For a connected host, pass the prompt to the owning skill and the media production loop, which show the model, cost and inputs for approval.

## Repairing a prompt that did not work

Look at the actual result first. Name the one visible defect, find the guide line that covers it, change one thing, and keep the rest. A model's refusal, a timeout or a weak take is not a reason to switch models; that decision goes back to model selection. Results vary between takes, so do not judge a prompt from a single take when the guide says takes differ.

## Honesty rules

- Parameters, limits, prices and version defaults change. Each guide carries a check date and source links; recheck before a paid run and before telling the user a feature exists.
- Never write a parameter the guide marks as unsupported or not found for that version. An unconfirmed item is offered as something to try, labelled as unconfirmed.
- Exact product shape, label text, logos and Korean copy are not guaranteed by any prompt. Keep the studio's source-fidelity route for them: real product inputs, compositing or layout, and inspection of the actual output.
- A real person's face or voice needs that person's consent whatever the model accepts.
