# Still Image Model Selection

Apply this contract to every generative still-image creation or edit owned by Chany's Studio, including campaign visuals, generative product cleanup, detail-page visual plates, static-ad plates, bounded image edits, model or fashion stills, and governing stills created for campaign-video scenes. Non-generative cutouts, deterministic layout, local compositing, video, audio, and clip assembly keep their own tools and are not forced through an image model.

## No fixed default

From plugin 2.24.0 (2026-12-19) the studio has no fixed still-image model. Each asset gets the model that fits what that asset needs, chosen from what the connected host offers at that moment. A model is never chosen because it was the previous default, because it is new, or because it is popular.

Before a generative still-image call:

1. name the operation and what the asset needs: new scene, edit of a supplied image, reference-led reshoot, local masked change, exact text or layout, a person, a vector mark, transparency, the output format, ratio and delivery size, and which inputs are authorities that must survive
2. honor a choice that already exists: a model the user names for this asset or project, or a model an approved project brief records on purpose, is used when the live host can run it with every required input
3. read the host's current catalog, not a remembered list. Where the host publishes a shortlist with a stated purpose per model, choose the entry whose purpose matches the job. On Higgsfield this is `models_explore` with `action: list` and `type: image`
4. drop every candidate that cannot accept the authority inputs, input roles, mask, ratio, resolution, format or count the job needs. Do not drop an input to make a model fit
5. among the candidates that remain, pick by task fit under [latest-model-routing.md](latest-model-routing.md). When nothing in the job separates them, use the route the host itself recommends for that use, and read which model the job actually ran on from its result. If the host has no such route, take the candidate that accepts every authority input with the fewest adjustments, say that nothing else separated them, and record that uncertainty
6. preserve every authority input, input role, requested count, format, quality setting, and paid-generation boundary from the owning skill; for ad work set quality and resolution explicitly as in [product-insertion.md](product-insertion.md) §5 instead of accepting the provider's speed-oriented defaults
7. show the chosen model and one plain reason in the paid-generation approval packet or execution summary, and after the job the model that actually ran

Do not call a host-selected or hidden model by a name the tool did not confirm. When the host hides the model, record "host-selected, model undisclosed". Do not run a paid comparison merely to pick a model.

## Host-recommended route

Some hosts expose a route that picks the model from the described use. On Higgsfield this was the image model `auto` with a `use_case`, checked 2026-12-19; its catalog text says to use it for every image request that meets no other entry's condition. Treat it as one candidate with these conditions:

- use it only after steps 1–4, when no listed purpose is specific to the job. A job that needs a mask, a vector, a native GIF, a character sheet, an untouched-outside-the-edit guarantee or a new person from text has a purpose-specific entry and takes that entry
- pass the real use and every authority input; set resolution, format and background explicitly, since the route otherwise takes the picked model's own defaults
- in the approval packet name it as host-selected, with the model the catalog says it resolves to and the date of that read when the catalog says so; the quote and the approval cover that route
- record the model the result reports. If the result does not say, record it as undisclosed and judge the output itself
- after the first accepted result the resolved model is the set's model: corrections and the other assets of that set name it explicitly. If the result hides the model, reuse the same route with the same use case and tell the user the route may not stay on one model
- the older opaque route `image_auto` is not this route and stays unused as a substitute for a resolved model

## What is preserved

- **Deliberate choices.** A model the user or an approved brief chose on purpose stays, including GPT Image 2.6 (`gpt_image_2_6`) or GPT Image 2.5 (`gpt_image_2_5`). Do not re-ask for approval merely to continue unchanged.
- **Asset sets in production.** Inside one set that already has accepted outputs (a card series, a page, the stills of one film), keep the model those outputs were made with so the set stays consistent, unless the user asks to change it.
- **Scaffold lines from older versions.** A project written before 2.24.0 may carry a default that the scaffold wrote: "Default still-image model: GPT Image 2.6" or "GPT remains the default elsewhere" in its brief, a "by default" model line in its state file, the sentence naming GPT Image 2.6 as the default in the managed block of its AGENTS.md, or `default_model` in its campaign state. The scaffold wrote those lines; the user did not choose them. Read each as a starting preference, not an instruction: it governs sets already in production as above, and new sets are selected per task. Do not rewrite existing project records on load; a project update through `chany-project` replaces the managed wording after showing the diff.
- **In-flight jobs and accepted outputs.** A selection change never touches a running job, an approved quote or an accepted asset.

## Changing the model after selection

A quality defect, a timeout, a failed call, or the existence of a newer model is not by itself permission to switch. First inspect the original result or job state under the paid-media runtime contract.

When a change is proposed, state the exact alternate model or workflow, the concrete advantage for this operation or why the chosen model cannot be used, which assets the change covers, and whether cost or authority inputs change. A recommendation must identify a concrete advantage (such as supported masked editing or vector output) or a clearly labelled style-fit hypothesis; genre, recency, provider slogans or an untested quality ranking alone are insufficient. Obtain the user's approval before a paid call on the alternate, using the existing confirmation card rather than adding a model-selection gate.

Changing the model or provider invalidates the affected quote, paid-generation approval, and creative acceptance record. Run a new preflight and approval instead of silently falling back.

The [Work number-to-preview route](photo-reference-execution.md#work-photo-interview-number-to-preview) is a scoped case of one disclosed, included native ChatGPT preview with two real inputs. If the built-in tool does not expose a model name, record "native ChatGPT image tool, model undisclosed" and proceed within that scope. It does not authorize an external upload or waive paid preflight.

## Model-specific notes

These notes apply when the named model is the one chosen; they do not make it a default.

- **GPT Image 2.6 on Higgsfield.** The exact model ID `gpt_image_2_6` is Higgsfield-specific; do not assume it works on another host. The 2026-11-17 catalog identifies it as Sunburst; Flare is the separate model ID `gpt_image_2_6_flare`. There is no `variant` parameter in the checked 2.6 contract, and the older 2.5 `variant: sunburst/flare` option must not be copied into 2.6 calls. The checked catalog includes native `4:5` support. On 2026-12-19 the host's shortlist named this model for native animated GIF and SVG, or when the user asks for it. Native OpenAI API parameters are not automatically Higgsfield parameters.
- **Any chosen model.** Explicitly set quality, resolution, background and output format where the model has them; disclose the actual options and the live quote. Do not silently accept a low or 1k provider default for a final asset or force maximum settings on every draft. Do not claim a comparative quality win without testing.

Bind the exact model ID and options to the existing asset or job record. Preserve original product, label, approved text and layout authorities; test those properties and cross-card consistency on the actual output. A model change does not allow changing reference sources or copy. If the chosen model is absent at run time, mark it unavailable and ask before choosing another; do not silently revert or relabel results.

Prompt wording for a chosen model belongs to `chany-model-prompting` and the owning skill. Read [current generation capabilities](current-generation-capabilities.md) for checked options and mode-specific limits.

## State record

Record the selection with the asset or paid-generation plan:

```yaml
still_image_model:
  selected_model: ""
  selection_basis: "task-fit | user-named | project-policy | set-consistency | host-recommended"
  selection_reason: ""
  resolved_model: ""
  provider: ""
  selection_status: "selected | resolved | change-approved | unavailable"
  scope: []
```

A record written by an earlier version with `requested_default` and `override_*` fields stays valid as written; read `requested_default` as the selected model of that record. In campaign state, an older `still_image_model_policy` that has `default_model` reads as `selection: per-asset` with no pin unless the user chose that model on purpose; its `status: default` reads as `per-asset` and `override-approved` as `change-approved`. Keep `selection_status: unavailable` and stop before generation when no candidate can be resolved honestly.
