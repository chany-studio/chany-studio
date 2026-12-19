# Live model routing for advertising production

This is a task router, not a frozen catalog or automatic permission to change models. Before every paid operation, inspect the connected host's current model/tool contract, input roles, limits, cost, availability, and account. If a named route is absent, do not invent the model ID or silently fall back.

From plugin 2.24.0 there is no fixed default model for stills or for video. Stills are selected per asset under [image-generation-runtime.md](image-generation-runtime.md); video is selected per shot under this router. A model the user or an approved brief chose on purpose stays, and a set with accepted outputs keeps its model. A recommendation is a proposal, not permission to run or to switch; obtain approval in the existing paid confirmation card. Do not force still-image policy onto video or non-generative editing. Read [current generation capabilities](current-generation-capabilities.md) for checked options, mode-specific lengths and input constraints, each with its check date.

## Select a workflow before a model

1. Reuse [content intent](content-intent.md), authoritative inputs, approved direction and acceptance criteria. Infer the operation from the requested change: create a new scene, edit an existing asset, remove a background, extend a frame/clip, set type/layout, or assemble footage. Do not regenerate an accepted asset for a deterministic text, crop or timing change.
2. Filter for actual execution support: source media roles/counts, required mask or first/last frame, edit mode, source duration, ratio, output format/resolution, audio, rights, account and writable/rendering capability. A genre label alone never passes this filter. A web feature is not proof of connector access. Reject routes that cannot accept product authority; do not drop an input to make a model fit. A reference reshoot under [reference-led-design.md](reference-led-design.md) needs support for the planned viewpoint/composition changes while retaining identity; cutout/background-only tools cannot satisfy it. An image-to-image/edit API may still perform a reshoot if its actual capabilities fit; select by operation, not endpoint name.
3. Among feasible routes, prioritize source fidelity and the requested deliverable, then the user's budget/deadline. Prefer a dedicated tool for cutout, outpaint, reframe, type, subtitles, upscale or assembly when it changes less and meets the job. Upscaling cannot repair false labels or broken geometry. Do not use an opaque `image_auto` route as a substitute for a resolved model. A host-recommended route such as Higgsfield `auto` is a candidate only under the conditions in the image contract, with the resolved model recorded.
4. Recommend one route and one plain-language reason. Start from what the job needs and the host's current shortlist, not from a remembered favorite; compare at most one relevant alternate when there is a task-specific advantage, not an unsupported "best" ranking. When nothing separates the feasible candidates, take the route the host recommends for that use and record the model it resolved to. If the host has no such route, take the candidate that fits every required input with the fewest adjustments and record that nothing else separated them. User/project model preferences remain authoritative unless infeasible, in which case explain the limitation and propose an alternative.
5. Bind the actual model, mode, variant, authority inputs, options, requested count, total stages, quote and reason to the existing asset/job plan. Confirm them once with direction/copy/cost under the beginner and paid-runtime contracts. "알아서 해줘" authorizes recommendation and preparation, not unlimited paid calls or a hidden model switch. Setup only records a provisional workflow; model resolution happens at production time.
6. Execute through the existing owner and media loop, inspect the actual result against the intended effect and preservation criteria, and use only bounded approved corrections. Failed or ambiguous jobs require job-state recovery, not another model call. A model change invalidates the affected quote and approval. Keep unrelated accepted outputs locked.

Do not send a model catalog to the user or add a separate skill per model; prompt wording for a chosen model lives in the one skill `chany-model-prompting`. Do not run a paid comparison merely to select a model. If evidence cannot distinguish candidates, take the host-recommended route or the model the set already uses, record the uncertainty and verify the output. Provider positioning is not comparative quality evidence or a conversion guarantee.

## Image candidates, not automatic genre assignments

The first six rows reflect the Higgsfield shortlist and its stated purposes read on 2026-12-19. GPT Image 2.6 options, Gemini Omni 1.2, Seedance 2.5/Flash, Genjutsu and Ad Multiplier Recreate were checked on 2026-11-17. Other rows are previously supported task-family examples from 2026-09-19, not newly verified availability; rediscover them live when needed. Recommendations are task-fit hypotheses, not same-condition quality benchmark results.

| Need | Candidate route | Decision boundary |
| --- | --- | --- |
| Product advertising, reference-led stills and general edits with no purpose-specific need | the host-recommended route (Higgsfield `auto` with the use case), or the model the user, the brief or the set already names | no fixed default; pass every authority input, set resolution and format explicitly, record the model the job resolved to |
| Native animated GIF or SVG | Sunburst `gpt_image_2_6`; `gpt_image_2_6_flare` | separate IDs, no variant argument; reference SVG is unsupported |
| Edit of a supplied image that must leave everything untargeted unchanged; character sheet; transparent generated design with references | `seedream_5_5` | the host lists it for these cases and not for generation from text alone; transparent PNG is not an exact-source cutout guarantee |
| New photorealistic person created from text | `soul_2` | not for objects, typography, image editing or keeping a face from a reference |
| Vector graphics, logos, icons, brand marks | `recraft_v4_1` | not for photos, people or image editing; no reference images in the verified contract |
| Faithful edit or 2–10 image composition on Meta's model, when the user asks for it | `muse_image_2_0` | up to 10 ordered images, 1k or 2k; short prompts came out flat in the host's tests, so state light, style and concept |
| Dense information, diagrams or integrated text | `nano_banana_pro`; `seedream_v5_pro` for instruction-led alternatives | compare only if helpful to the concrete brief; exact Korean/price/legal text still needs proofing or deterministic typesetting |
| Masked local edit | `nano_banana_2` or supported masked/composite tool | verified mask and image roles are a concrete reason to propose an override; untouched pixels still require comparison |
| Brand-color/material/composition instruction | `flux_2` | candidate when the stated controls help; no exact color-match or superior fidelity guarantee |
| Adult fashion/portrait editorial | `soul_2` | optional task-fit proposal for a new person; retain identity/consent and garment locks; never choose solely from industry name |
| Cinematic governing still | `soul_cinematic` or `cinematic_studio_2_5` | optional film-direction proposal; reuse an accepted governing still instead of creating an extra test |
| Frame expansion | dedicated outpaint or `flux_2_pro_outpaint` | first consider crop/layout; preserve original region; generative alternate still needs scoped consent |
| Cutout, typography/layout, enlargement | supported dedicated background removal, layout/composite or upscale tool | avoid generative reconstruction when source pixels must remain exact; verify alpha, copy and intended delivery size |

## Video, revision and specialized routes

| Need | Candidate route | Why it may fit | Boundary |
| --- | --- | --- | --- |
| General text or reference-led video, edit, or extension with no more specific need | the host-recommended route (Higgsfield video `auto`, which resolved to Seedance 2.6 on 2026-12-19), or the Seedance version the film already uses (`seedance_2_6`, `seedance_2_5`, their Flash variants) | multimodal references, video edit/extension, explicit native audio, 4–30 s, up to 4K | no fixed default; record the resolved model; Flash variants have lower limits; 4K and any draft/final lifecycle need their own quote |
| Dialogue-led performance, interview, UGC or broadcast formats where a voice must hold through the clip | `muse_video_2_0` (the host lists it for when the user asks for Meta Muse Video 2.0) | native audio always on, up to 20 image, 5 video and 5 audio references, edit and extension | 720p only, 4–30 s; action and object handling were weak in the host's tests; delivery above 720p needs an upscale or finishing step |
| Lower-cost video with native audio | `magi_2` | text, first/last frames, image, video and audio references | fixed 1080p output and slower renders |
| Anime video from text alone | `kling_4_5_preview` | 480p drafts and 1080p finals | not for a request with reference images or frames |
| Source-preserving video change, not a new commercial | campaign-video [bounded video edit](../../chany-campaign-video/references/video-edit.md) | selects edit operation and preserve scope before a model | no mandatory new still, strategy interview or photo board |
| Product/person motion with first/last frames | `kling3_0` | keyframes and audio controls | test interactions and continuity; do not assume web multi-shot UI is exposed |
| Short cinematic scene or atmosphere | `veo3_1` | source-frame and cinematic/audio candidate | verified connector durations were 4/6/8s; do not import website limits |
| Ordered independent edits of one 4–30s ad | `ad_multiplier` through `chany-ad-variants` | preserves source structure while changing targeted content | not ordinary generation or Cartesian combinations |
| Whole-ad remake or hook/CTA regeneration | `ad_multiplier_v2` through `chany-ad-variants` | recreate or sections with source reuse | inspect inserted length, preserved regions, partial completion and charges; not exact full-source preservation |
| Product replacement in an authorized source clip | `hf_mult_replace_object` or scoped `hf_mult_replace_object_flash` | reference-guided replacement | full: 30 images; Flash: 10; one 4–30s source, whole-clip QA |
| Start/end-frame storyboard or synchronized audio | `flux_3_video` | multi-frame generation and audio | verify duration and required media roles |
| Edit up to the supported source window | `flux_3_video_edit` | prompt-led source-video edit | no automatic full-length assumption |
| High-resolution source-video edit | `kling_video_edit` | optional references and up to the live quality modes | validate source fidelity and text/audio preservation |
| Native-audio multimodal generation/edit/extend | `gemini_omni_flash_1_2` | first/last frames, references and source edits | text/single first 3–15s; references/first+last 3–10s; edit source 3–15s; extend source 1–30s + 3–10s |
| Short expressive video with image/audio reference | `grok_video_v15` | multimodal short-form generation | no default preference over product-fidelity routes |
| Typography-heavy still editing | `openai_hazel` | live catalog describes stronger text rendering/editing | limited live aspect ratios; chosen for typography-led edits, not for general stills |
| Logo, icon, vector, flat product mockup | `recraft_v4_1` | vector/utility modes and palette control | no reference images in the verified contract; do not use for source-faithful product insertion |
| YouTube-to-social recut | `clipify` through `chany-shortform-recut` | clip selection, crop and subtitle controls | one authorized YouTube URL per verified job |
| Product mesh | `meshy_v7_image_to_3d` or current multi-view model | textured GLB, topology/PBR options | reconstructed geometry is not CAD truth |
| Editable 3D ad scene and camera previs | 3D Jutsu through `chany-product-3d` | scene objects, lighting, camera and animation | separate scene project from mesh generation |

## Reusable decision record

Add this compact decision to the existing asset specification or paid-generation plan, not a separate state file: intended effect and placement; operation and owner; authority/preserve scope; the selection basis (task fit, user preference, project policy, set consistency or host recommendation); proposed and resolved model/mode/options; one task-fit reason; live schema check date and constraints; quote/approval reference; unresolved limitations. Mark selection `proposed`, `resolved`, `approved`, or `unavailable` honestly. Stills retain the separate `still_image_model` fields required by their runtime. A recorded recommendation is not an execution approval.

Pass the same record at handoffs. Re-resolve only if inputs, operation, requirements, model access or the provider contract changed; paid preflight still applies to each billable operation. Do not ask the user to choose models again after an unchanged decision was accepted.

Do not display these model tables to a beginner unless explicitly comparing choices. Explain any material cost/fidelity trade-off in plain Korean and show the exact resolved tool/model in the existing confirmation card. The repository research memo `docs/HIGGSFIELD-MODEL-RESEARCH-2026-09-19.md` preserves source URLs and research limitations; installed execution must rely on the current connected contract, not that repository-only memo.
