# Packshot and product-source standard

The working standard for product and food source assets: cutouts, white packshots and corrected captures. It defines how a clean commercial source looks and how to check it. The original product remains the authority; this standard never licenses reshaping, recoloring or relabeling it.

Numbers are professional starting values. A marketplace's current image rules and the brand's own guidelines outrank them; confirm marketplace rules at delivery rather than from memory.

## 1. The asset brief — required fields

| Field | Level of detail |
|---|---|
| Deliverable | Transparent cutout, white packshot, cleanup or capture correction — one |
| Canvas | Pixel size, aspect ratio, product fill, margins |
| View | Front, three-quarter, side, back, top-down, or the source's existing view |
| Surface type | Matte, glossy, transparent, metallic, fabric, food — decides the lighting logic |
| Shadow | None, soft contact, or natural drop; its opacity and softness |
| Fidelity locks | Shape, proportions, color values, label text, cap and closure state, fill level |
| Uncertainty | Details the source does not show clearly, recorded as unknown |

## 2. Framing

- **Fill:** the product occupies 80–85% of the longer canvas side for a single item; sets and tall thin items may go lower so nothing touches the edge.
- **Margins:** equal left and right; the optical center sits slightly above the geometric center.
- **Angle:** front view for labels; three-quarter (30–45° rotation, camera 10–20° above) to show volume; top-down for flat items and plated food.
- **Verticals:** package edges are vertical and parallel. Correct keystone before anything else.
- **Lens look:** a long lens look (85–100mm) keeps proportions true; wide-angle distortion on packaging is a defect.
- **Resolution:** at least 2000 px on the longer side for commerce zoom; larger when the asset feeds print or crops.

## 3. Light by surface

| Surface | What a clean source shows | Common defect |
|---|---|---|
| Matte (paper, cardboard, soft-touch) | Even, soft light from both sides; gentle gradient that shows form; readable texture | Flat, shadowless shape with no volume |
| Glossy (lacquered, plastic) | One or two long clean highlight bands running the height of the product; label text not broken by glare | Hot spots, room reflections, glare across the label |
| Transparent (glass, clear plastic) | A bright clean background through the product with dark defined edges, or dark field with bright edges; contents visible | Grey muddy glass, lost edges on white |
| Liquid | Backlit so color glows; true fill level; no bubbles unless carbonation is the point | Opaque dark liquid, wrong color |
| Metallic | Smooth light-to-dark gradients; controlled dark lines for edge definition | Blotchy reflections of the room |
| Fabric | Raking light that shows weave and stitching; true color | Flattened texture, color cast |
| Food | Light from behind or the back-side to show moisture and texture; highlights on wet surfaces | Front flash flatness, dry-looking surface |

Color is judged against the source and, where available, a neutral reference. White packaging stays white without clipping; black packaging keeps visible detail.

## 4. Shadow and ground

- **Transparent cutout:** no floor, glow, shadow or background. Supply the shadow as a separate layer only when requested.
- **White packshot:** pure `#FFFFFF` background. A soft contact shadow directly under the product at 5–15% darkness grounds it; nothing longer unless requested.
- **Reflection:** only when requested; it fades to nothing within 20–30% of the product height and never duplicates label text legibly.

## 5. Cleanup limits

Remove dust, fingerprints, scratches from handling, stray fibers and capture color casts. Keep everything that belongs to the product: embossing, seams, legitimate texture, batch areas, the real cap and closure. Do not sharpen label text into different letters, straighten a deliberately asymmetric shape, fill a product to a level the source does not show, or invent a side the source does not reveal.

## 6. Acceptance checks

Compare with the original at 100% and 200%.

| Item | Accepted when |
|---|---|
| Identity | Shape, proportions and closure state match the source |
| Label | Every legible character matches; nothing invented where the source was unreadable |
| Color | Product colors match the source side by side; whites and blacks hold detail |
| Edges | Clean on both a white and a dark test background; fine parts, holes and transparent areas are correct |
| Alpha | A real alpha channel is present for cutouts; no painted checkerboard, no fringe color |
| Background | White packshots measure pure white at the corners and edges |
| Geometry | Verticals are vertical; no wide-angle distortion |
| Shadow | Matches the brief: none, or soft and directly under the product |
| Canvas | Size, fill and margins match the brief |
| Original | The untouched source is preserved next to the output |
