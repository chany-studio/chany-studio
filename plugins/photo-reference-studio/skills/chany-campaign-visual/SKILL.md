---
name: chany-campaign-visual
description: "제품 사진과 고른 레퍼런스로 광고 사진·제품 촬영 이미지를 만들거나 1번으로 만들어줘 같은 선택을 실행한다. Use both product identity and selected reference composition inputs; Behance for missing still styling. Create master campaign visuals, not for finished-copy posters/banners (chany-ad-creative) or page-module sets."
---

# Chany Campaign Visual

For an attached product photo, including image-only Chany intake, read [two-image fidelity](../chany-studio/references/photo-match-fidelity.md). Keep original product + selected reference in the actual image call, measure composition/light, transcribe legible label text, and inspect/correct within the existing bound. Behance is the automatic default; read [Behance search and display](../chany-studio/references/behance-reference-search.md); do not replace a blocked index with retailer images or paid searches.

For product-photo/reference work, read [photo reference execution](../chany-studio/references/photo-reference-execution.md) before a generic image-tool skill. A user's numbered selection must reach the generator as the exact reference image; the product photo alone is insufficient.

Create one commercially useful staged image or master key visual from authoritative subject, place, interface, person, or event sources. The result should define a reusable campaign system, not merely an attractive isolated render.

Every user-facing turn follows the shared [beginner experience contract](../chany-studio/references/beginner-experience.md): quick start by default, plain Korean without internal field names, and one confirmation card before any paid generation.

Translate everyday look words into professional photo and film direction, and offer the plain-words guided card when the user wants control, following [plain-language direction](../chany-studio/references/plain-language-direction.md).

Read [references/visual-production.md](references/visual-production.md) for formulas, prompt structure, campaign locks, and QA.

When the visual includes a person, a lived-in interior or a scene that must look photographed, also apply the [photoreal image standard](../image-asset-production/references/photoreal-image-standard.md): fill its brief fields for camera, lens look, composition, key light, contrast and surface texture, and use its acceptance checks alongside this skill's QA. Product identity, label text and the selected reference's composition remain the authority; the standard adds specificity and never replaces the two-image fidelity rules above.

Read the shared [creative-direction system](../chany-studio/references/creative-direction-system.md) and [current creative signals](../chany-studio/references/current-creative-signals.md). If no direction has been approved, route through `chany-creative-direction` before paid production; it must propose three brand-specific territories and recommend one rather than defaulting to a generic premium render.

Before generative still-image work, read and follow the shared [image model default](../chany-studio/references/image-generation-runtime.md) and [live model routing](../chany-studio/references/latest-model-routing.md). Use GPT Image 2.6 (`gpt_image_2_6`) unless a scoped override meets that contract. Use typography/vector specialists only for the precise layer they improve, not as an unreviewed replacement for the master product image. Execute and resume generated visuals through `chany-media-production-loop`, which owns the stable job record, paid preflight, inline inspection, and bounded correction; keep this skill as the creative owner.


For an explicit product/service replacement in a chosen reference layout, follow [reference insertion](../chany-studio/references/reference-insertion.md) before applying a new-scene default. Keep this skill as owner when its deliverable fits.

## Workflow

1. Read the applicable industry direction packet and carry forward its journey stage, proof objects, must-capture list, directing rules, claims gates, and human-review requirement.
2. Build the subject lock from the original source and separate visible facts from uncertainty.
3. Compile the approved creative direction into an explicit production brief covering outcome, authority inputs, scene and subject, art direction, copy and layout, preservation locks, exclusions, output use, and measurable acceptance. Preserve the six production dimensions—subject, mood, composition and camera, light, environment, and output use—inside that structure.
4. Use a selected reference only for composition, camera, light, palette, material, props, depth, and mood. Exclude its subject, person, packaging, logo, copy, price, and branded layout. For a supplied product, follow [product insertion](../chany-studio/references/product-insertion.md): separate physical identity from source-photo pose, plan a reference reshoot, prepare a clean input only if needed, use separately roled inputs when supported, and check product identity and reference composition independently. Preserve the original pose for explicitly bounded edits, not by default for a new scene. Then offer optional upscale and extra ratios when needed.
5. For a master key visual, establish one campaign idea, palette, lighting logic, material or prop device, copy zones, and crop-safe area.
6. Generate only the requested asset, inspect it against the original source and industry failure gates, and run the shared bounded creative quality loop. The default bound is one initial attempt plus at most one defect-specific correction within the approved attempt and credit ceiling; stop and return a labeled draft when its escalation conditions apply.

When downstream assets are planned, approve the master direction before sending its campaign lock to `chany-ad-creative`, `chany-detail-page`, or `chany-campaign-video`.

Inspect the connected tool schema before use. If authentication is required, use the host login flow and never request secrets. If the connected tool cannot produce the requested result, return the complete brief and prompt and state the exact missing capability.

Paid submission, recovery, and scope changes follow the shared runtime contract exactly. Never blindly resubmit after a timeout, disconnect, or unknown charge state; inspect the original job or receipt first. A changed request requires a new paid-generation preflight and approval under that contract.

## Native production handoff

Use `image-asset-production` when the deliverable needs a consistent character, expression, pose or scene-source set for animation. Keep the accepted visual brief and reference roles authoritative. Follow [native production integration](../chany-studio/references/native-production-integration.md).
