---
name: travel-photo-abstraction
description: Analyze an uploaded travel or everyday photograph as a visual system and encode its distinctive subjects and measurable relationships as a sparse photo-plus-abstraction editorial artwork. Use for visual-memory diagrams, companion abstract panels, or variants derived from actual shapes, counts, positions, proportions, colors, directions, depth, and spatial rhythm. Preserve the photograph cleanly by default; use grain, aged paper, or film treatment only when explicitly requested.
---

# Travel Photo Abstraction

Treat the task as visual analysis followed by information reduction. Build recognition from source relationships, not from a generic style.

## Required workflow

1. Run `scripts/check_installation.py`. Stop and report an incomplete installation if it fails.
2. Confirm that a built-in image generation/editing tool is actually callable. If it is absent, unavailable, denied, or fails, stop and tell the user. Never substitute SVG, Canvas, HTML/CSS, presentation shapes, Pillow, ImageMagick, or other programmatic drawing for the generated artwork.
3. Inspect the **original uploaded photograph** as the sole content source. Read [references/analysis-method.md](references/analysis-method.md), [references/style-guide.md](references/style-guide.md), and [references/run-log-template.md](references/run-log-template.md). Never substitute a previous generated diptych, edited derivative, screenshot, or recompressed export when the original is available.
4. Treat every `assets/style-references/memory-reference-*` image as part of the bundled reference library. Inspect 2–4 structurally relevant files from that complete library for each task, selecting by composition and relationships rather than merely color or mood.
5. Record the primary element's identity, shape, count, normalized position, relative scale, color, direction, and depth. Identify one structural axis plus meaningful intervals, gaps, overlaps, clusters, or repetitions. Identify distinct source-derived color roles that can support restrained emphasis.
6. Complete the abstraction-plan worksheet in `analysis-method.md`. Map every proposed mark to a named source fact; remove decorative marks.
7. Use one primary motif family and at most two supporting families. Preserve counts, coordinates, size ratios, directions, spacing, asymmetry, occlusion, and negative-space distribution before literal likeness. Slightly prefer using different source-derived colors to distinguish meaningful marks when the photograph supplies them; never invent color variety or override structural hierarchy.
8. Give the lower panel more area than the photograph whenever the crop allows. Keep the motif around the middle or lower-middle, at 25–40% of panel width, with 70–85% empty space.
9. Determine the archive number before generation. Use `NO. 001` for the first completed artwork; otherwise continue the highest completed number. Reserve the number only for the selected final.
10. Prepare exactly two archive lines: line 1 is `DD MON YYYY`, using verified capture date or otherwise the artwork creation date; line 2 is a concrete, quiet, image-derived English phrase of 1–3 uppercase words.
11. Use the built-in image generation/editing tool with the original photograph as edit target and sole content source. Preserve the photograph faithfully and construct only the abstract panel from the written mapping.
12. Place exact `NO. 00X` microtype at the upper-right of the lower panel. Place the two archive lines in another empty corner. Add no other text.
13. Use **CLEAN mode by default**. Preserve source exposure, white balance, saturation, black level, highlight brightness, local contrast, sharpness, and visible detail. Add no film grain, paper grain, sensor noise, haze, bloom, vignette, faded blacks, global color cast, or film grading. Use a uniform light neutral-ivory lower field near `#F3F0E8` and clean matte shapes with crisp controlled edges. Texture must be imperceptible at normal viewing size.
14. Use **ARCHIVAL mode only when the user explicitly asks** for grain, film, aged paper, faded color, or archival surface. Apply texture only to the lower panel unless photographic grading is also explicitly requested. Keep it subtle and never compound it through recursive generation.
15. Inspect the output side by side with the original. Reject and regenerate if the photographic panel becomes darker, warmer, grayer, less saturated, softer, noisier, or more compressed; if flat regions gain visible speckles; if a mark lacks source correspondence; if empty space falls outside 70–85%; or if archive text is wrong.
16. For every revision, restart from the original photograph. Recursively edit a generated output only for an explicitly requested local correction that cannot be made from the original.
17. Run `scripts/validate_output.py` on the candidate when Python and Pillow are available. Treat any machine-check failure as rejection. The script does not replace the side-by-side visual checks in step 15.
18. Complete the run log from `references/run-log-template.md`, including the actual model and image tool when visible. Never claim a tool or model that cannot be verified.
19. Save one polished result with a descriptive non-overwriting filename. Increment the sequence only after the final is saved.

## Generation prompt scaffold

```text
Use case: visual distillation
Asset type: photo-plus-abstract editorial study
Input image: Image 1 is the original edit target and sole content source. Do not use a generated derivative. Preserve photographic identity and do not invent hidden content.
Layout: portrait 4:5 diptych; photograph above and a visually larger clean neutral-ivory panel below. Keep the motif at 25–40% of lower-panel width and preserve 70–85% empty space.
Surface mode: CLEAN. Preserve the photograph's original exposure, white balance, saturation, black level, highlights, local contrast, sharpness, detail, and noise profile. Add no grain, noise, paper texture, haze, bloom, vignette, faded blacks, color cast, or global film grading. Use a uniform lower field near #F3F0E8 with clean matte marks and crisp controlled edges.
Color emphasis: slightly prefer several distinct accent roles sampled from the original photograph when they clarify different source facts. Preserve their original saturation, luminance hierarchy, and approximate dominance. Do not force extra colors into a monochrome source.
Archive label: place exact "NO. 00X" as extremely small, widely tracked, low-contrast monospaced type at the upper-right of the lower panel.
Archive information: place exactly two other tiny lines in another empty corner. Line 1: "DD MON YYYY". Line 2: "[1–3 WORD IMAGE-DERIVED PHRASE]".

Core visual evidence:
- Primary element: [identity, shape, count, position, scale, color, direction]
- Structural axis: [horizon, vertical, curve, or diagonal and normalized location]
- Spatial rhythm: [intervals, clusters, gaps, depth, overlap, or repetition]
- Secondary evidence: [at most two supporting relationships]

Abstraction mapping:
- [source fact] -> [minimal mark + relative placement + relative size]
- [source fact] -> [minimal mark]
- [source fact] -> [minimal mark]

Removal decision: omit [textures, background detail, or low-information objects].
Constraints: preserve source relationships before likeness; every abstract mark needs source justification; one primary motif family and at most two supporting families; quiet, isolated, sparse, restrained.
Avoid: generic style transfer, literal tracing, complete illustration, decorative filler, regularized spacing, invented symmetry, invented content, large text, watermark, visible grain, speckles, dirty paper, yellow cast, gray veil, crushed shadows, dimmed highlights, desaturation, haze, or cumulative image degradation.
```

## Output rules

- Default to one result and CLEAN mode.
- Preserve identity-sensitive subjects and existing occlusions. Never reconstruct concealed faces, bodies, or structures.
- Vary abstractions through different valid source evidence or symbol mappings, not arbitrary color themes.
- Favor restrained differentiation among source-derived accent colors, not decorative recoloring.
- If the lower panel cannot be explained as a short source-to-mark list, simplify it.
- Keep text limited to `NO. 00X` plus exactly two archive lines, all peripheral and nearly invisible.
- Treat any new photographic grain, tonal drift, color cast, or softness as a failed output, not as acceptable atmosphere.
- Return no artwork when the required image generation/editing tool was not actually called successfully.
