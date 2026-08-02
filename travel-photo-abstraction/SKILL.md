---
name: travel-photo-abstraction
description: Analyze an uploaded travel or everyday photograph as a visual system, identify its most distinctive subjects and measurable relationships, then encode only those essential facts as a sparse editorial abstraction using flat color blocks, geometric shapes, fine lines, dots, silhouettes, or hand-drawn symbols. Use when the user wants a photograph distilled into the bundled photo-plus-abstraction language, a visual-memory diagram, a companion abstract panel, or variants derived from the image's actual shapes, counts, positions, proportions, colors, directions, depth, and spatial rhythm—not a generic style transfer.
---

# Travel Photo Abstraction

Treat the task as **visual analysis followed by information reduction**. Do not begin from a preferred art style and force the photograph into it. The abstraction must function as a compact visual model of the source.

## Required workflow

1. Inspect the uploaded image as the content source. Read [references/analysis-method.md](references/analysis-method.md) and [references/style-guide.md](references/style-guide.md).
2. Select a structural pattern from `references/style-guide.md`—such as one luminous object, repeated forms, motion streaks, distributed dots, horizon plus figure, or radial structure. Select by similarity of composition and relationships, not merely by color or mood.
3. Complete a visual inventory before prompting or generating:
   - identify the most distinctive core element;
   - record its shape, count, normalized position, relative scale, color, orientation or motion;
   - identify one structural axis and the important intervals, clusters, gaps, overlaps, depth changes, or repetitions;
   - identify what can be removed without destroying recognition.
4. Write a compact **abstraction plan** using the worksheet in `analysis-method.md`. Every proposed mark must map to a named source fact. Remove marks that only decorate.
5. Choose the smallest symbol vocabulary that preserves recognition: flat block, circle or dot, thin line, short bar, simplified silhouette, repeated module, or hand-drawn sign. Use one primary motif family and at most two supporting families.
6. Preserve relationships before likeness. Keep counts or count groups, coordinates, size ratios, directions, spacing, asymmetry, occlusion, and negative-space distribution. Do not center, equalize, regularize, complete, or prettify them unless the photograph does.
7. Choose a layout only after the abstraction plan is stable. Give the warm-paper lower panel more area than the photograph whenever the source crop allows it; do not force an exact 50/50 or 45/55 split. Place the abstract motif around the middle or lower-middle of that panel, let it occupy only 25–50% of the panel width, and preserve 70–85% empty space. Allow a slight off-center shift when it improves quiet asymmetric balance.
8. Determine the archive number before generation. Use `NO. 001` for the first completed artwork in a series; otherwise count the completed final artworks in the current series and use the next number, padded to three digits. If an explicit existing sequence is present, continue from its highest number instead. Reserve the number only for the selected final, not discarded drafts.
9. Prepare exactly two lines of photographic archive information. Format line 1 as `DD MON YYYY`: use a verified capture date from EXIF or the user when available; otherwise use the artwork creation date, never a guessed capture date. Write line 2 as an image-derived English atmosphere phrase of only 1–4 uppercase words. Keep it concrete and quiet, not a slogan or invented narrative.
10. Use the built-in image generation/editing tool. Include the uploaded image as the edit target and content source. Instruct it to preserve the photographic panel faithfully and construct the abstract panel from the written mapping. Always place the exact archive label `NO. 00X` in extremely small type at the upper-right of the lower panel. Place the two-line archive information in whichever other empty corner best balances the motif; never compete with the archive number or fill space decoratively.
11. Keep surface treatment secondary: warm paper, restrained grain, muted source-derived color, the archive number, and the two-line information may support the result but must never substitute for analysis.
12. Inspect the output against the source and the abstraction plan. Reject or iterate if a mark lacks a source correspondence, if a distinctive relationship was lost, if the lower panel is not visibly larger when appropriate, if the motif exceeds its scale budget, if empty space falls outside 70–85%, if the archive number is missing or incorrect, if the two archive lines are missing, inaccurate, long, prominent, or poorly placed, or if the result reads as a generic illustration, poster template, or filter.
13. Save one polished result with a descriptive non-overwriting filename. Increment the sequence only after the final is saved.

## Generation prompt scaffold

```text
Use case: visual distillation
Asset type: photo-plus-abstract editorial study
Input image: Image 1 is the edit target and sole content source. Preserve its photographic identity and do not invent hidden or absent content.
Layout: portrait 4:5 diptych; photograph above and a visually larger warm-paper abstract panel below; choose the split for beauty rather than an exact percentage. Keep the motif in the middle or lower-middle at 25–50% of the lower-panel width and preserve 70–85% empty space.
Archive label: place the exact sequential label "NO. 00X" in extremely small, widely tracked monospaced type at the upper-right of the lower panel.
Photographic archive information: place exactly two additional extremely small lines in the most compositionally suitable empty corner other than the upper-right. Line 1: "DD MON YYYY" using verified capture date or, if unavailable, artwork creation date. Line 2: "[1–4 WORD IMAGE-DERIVED ATMOSPHERE PHRASE]". Keep both lines low-contrast and subordinate.

Core visual evidence:
- Primary element: [identity, shape, count/count group, position, scale, color, direction]
- Structural axis: [horizon/vertical/curve/diagonal and its normalized location]
- Spatial rhythm: [intervals, clusters, gaps, depth progression, overlap, repetition]
- Secondary evidence: [at most two supporting relationships]

Abstraction mapping:
- [source fact] -> [minimal mark], placed at [relative position], sized [relative ratio]
- [source fact] -> [minimal mark]
- [source fact] -> [minimal mark]

Removal decision: omit [textures/background/detail] because they do not carry recognition.
Constraints: preserve source relationships before literal appearance; every visible abstract mark must have a source justification; use one primary motif family and at most two supporting families; keep the lower field quiet, isolated, sparse, restrained, and slightly asymmetric when useful.
Avoid: generic style transfer, literal tracing, complete illustration, decorative filler, regularized spacing, invented symmetry, invented content, large text, logo, or watermark.
```

## Output rules

- Default to one result, but perform the analysis before generation even when it is not shown to the user.
- Keep the original photograph visually faithful; do not make film grading the main transformation.
- Preserve identity-sensitive subjects and existing occlusions. Never reconstruct concealed faces, bodies, or structures.
- Vary abstractions by choosing different valid core evidence or symbol mappings, not by applying arbitrary color themes.
- If the abstract panel cannot be explained as a short list of source-to-mark mappings, simplify it again.
- Keep text limited to the required `NO. 00X` label plus exactly two photographic archive lines. Render all three lines peripherally and nearly invisible at normal viewing size.
