---
name: travel-photo-abstraction
description: Analyze an uploaded travel or everyday photograph as a visual system and encode its distinctive subjects and measurable relationships as a sparse CLEAN photo-plus-abstraction editorial artwork. Use for visual-memory diagrams, companion abstract panels, or variants derived from actual shapes, counts, positions, proportions, colors, directions, depth, and spatial rhythm. Protect the original photograph from generative rewriting by generating the lower panel separately and composing it deterministically.
---

# Travel Photo Abstraction

Treat the task as visual analysis followed by information reduction. Build recognition from source relationships, not from a generic style.

## Non-negotiable delivery contract

- Treat the image-generation result as a temporary abstract-panel asset. Never display or return it to the user.
- Obtain real local filesystem paths for the untouched original and generated abstract panel. If either path is unavailable, stop and return no artwork.
- Produce the deliverable only with `scripts/finalize_artwork.py`; do not run the compositor and validator separately for final delivery.
- Return an image only after the finalizer prints `DELIVERY PASS`. Return only its output path, never the generated panel path.
- If generation, local saving, composition, or validation fails, return no image and name the failed stage. An abstract panel without the original is always an intermediate failure.

## Required workflow

1. Run `scripts/check_installation.py`. Stop and report an incomplete installation if it fails.
2. Confirm that a built-in image generation tool is callable. If it is absent, unavailable, denied, or fails, stop and tell the user. Use programmatic tools only for deterministic composition, exact microtype, and validation; never use them to draw the abstract motif.
3. Inspect the **original uploaded photograph** as the sole content source. Read [references/analysis-method.md](references/analysis-method.md), [references/style-guide.md](references/style-guide.md), [references/structural-reference-index.md](references/structural-reference-index.md), and [references/run-log-template.md](references/run-log-template.md). Never use a generated derivative, screenshot, or recompressed export as the source.
4. Select and inspect 2–4 of the 19 bundled images using `structural-reference-index.md`. Select by source relationship and subject structure. Use all 19 as the eligible library; do not select by surface texture, text, or color mood.
5. Record the primary element's identity, shape, count, normalized position, relative scale, color, direction, and depth. Identify one structural axis plus meaningful intervals, gaps, overlaps, clusters, or repetitions. Identify distinct source-derived color roles that can support restrained emphasis.
6. Complete the abstraction-plan worksheet in `analysis-method.md`. Map every proposed mark to a named source fact; remove decorative marks.
7. Use one primary motif family and at most two supporting families. Preserve counts, coordinates, size ratios, directions, spacing, asymmetry, occlusion, and negative-space distribution before literal likeness. Slightly prefer using different source-derived colors to distinguish meaningful marks when the photograph supplies them; never invent color variety or override structural hierarchy.
8. Preserve the full original photograph without cropping. Use an upper/lower diptych for landscape or square sources; use a left/right diptych for portrait sources unless the user requests otherwise. Give the abstract panel 1.10–1.60 times the photograph's corresponding displayed dimension. Keep the motif around the middle or lower-middle, normally at 25–50% of panel width; allow up to 60% for wide silhouettes, repeated populations, or strong framing relationships. Preserve 65–85% empty space.
9. Determine the archive number before generation. Use `NO. 001` for the first completed artwork; otherwise continue the highest completed number. Reserve the number only for the selected final.
10. Prepare exactly two archive lines: line 1 is `DD MON YYYY`, using verified capture date or otherwise the artwork creation date; line 2 is a concrete, quiet, image-derived English phrase of 1–3 uppercase words.
11. Use the image generation tool to create only an abstract panel matching the planned responsive composition. Supply the original photograph for visual analysis, not as an edit target. Require no photograph, border, frame, text, number, date, caption, color swatch, signature, or watermark. Save the result to a local intermediate file; do not display or return it.
12. Use **CLEAN mode only**. Generate a uniform neutral-ivory field near `#F3F0E8`. Use clean matte marks with subtly organic contours when the selected structural references call for them; keep texture out of the field and imperceptible inside marks. Add no film grain, paper grain, sensor noise, handmade paper, watercolor bloom, haze, stain, vignette, faded blacks, or color grading.
13. Reject and regenerate the lower panel if a mark lacks source correspondence, empty space falls outside 65–85%, the motif exceeds its planned responsive envelope, the field contains visible texture, or any text appears.
14. Run `scripts/finalize_artwork.py ORIGINAL ABSTRACT_PANEL FINAL --number "NO. 00X" --date "DD MON YYYY" --phrase "WORDS"`. This command composes and validates in one fail-closed operation. Never create the final through an image-generation tool.
15. Confirm that the final output contains exactly three text items: `NO. 00X`, `DD MON YYYY`, and the 1–3 word uppercase phrase. Add no other metadata, color swatches, captions, place names, camera data, GPS, `FRAME`, or `STUDY` text.
16. Inspect the final output side by side with the original. Reject it if the photo has any crop or any tonal, color, sharpness, content, grain, or exposure change beyond proportional resize.
17. For every revision, regenerate only the lower panel from the original analysis; never recursively edit the final composite.
18. Require `DELIVERY PASS` from `finalize_artwork.py`. It runs validation with the original and removes the candidate on failure. Treat a missing output, missing pass message, or photographic pixel mismatch as rejection.
19. Complete the run log from `references/run-log-template.md`, including the actual model, image tool, generated panel, and composition command. Never claim a tool or model that cannot be verified.
20. Save one polished result with a descriptive non-overwriting filename. Increment the sequence only after the final is saved.

## Generation prompt scaffold

```text
Use case: visual distillation
Asset type: abstract lower panel only, for later deterministic composition
Input image: Image 1 is visual evidence only, never an edit target. Generate no photographic panel and do not reproduce the photograph.
Layout: responsive lower panel planned for a full-frame photograph above it. Keep the motif at 25–50% of panel width, or up to 60% for a structurally wide subject, and preserve 65–85% empty space.
Surface mode: CLEAN ONLY. Use a uniform field near #F3F0E8. Use clean matte marks with subtly organic contours when supported by the selected references. Add no grain, noise, paper texture, fibers, watercolor bloom, haze, vignette, stains, faded color, or grading.
Color emphasis: slightly prefer several distinct accent roles sampled from the original photograph when they clarify different source facts. Preserve their original saturation, luminance hierarchy, and approximate dominance. Do not force extra colors into a monochrome source.
Text: generate no text of any kind. The deterministic compositor adds the exact archive number, date, and phrase later.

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
Avoid: photograph, diptych, generic style transfer, literal tracing, complete illustration, decorative filler, regularized spacing, invented symmetry, invented content, any text, numbers, captions, color swatches, watermark, visible grain, speckles, dirty paper, yellow cast, gray veil, watercolor, haze, or texture.
```

## Output rules

- Default to one result and CLEAN mode.
- Preserve identity-sensitive subjects and existing occlusions. Never reconstruct concealed faces, bodies, or structures.
- Vary abstractions through different valid source evidence or symbol mappings, not arbitrary color themes.
- Favor restrained differentiation among source-derived accent colors, not decorative recoloring.
- If the lower panel cannot be explained as a short source-to-mark list, simplify it.
- Keep final text limited to `NO. 00X`, the date, and the phrase, all added during deterministic finalization.
- Treat any new photographic grain, tonal drift, color cast, or softness as a failed output, not as acceptable atmosphere.
- Return only the file that received `DELIVERY PASS`; never return the temporary abstract panel.
