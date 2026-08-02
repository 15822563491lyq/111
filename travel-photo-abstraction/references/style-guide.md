# Style Guide

## Visual thesis

Pair an observed moment with a compressed visual model. Recognition must come from preserved variables—shape, count, position, scale, direction, depth, rhythm, overlap, and negative space—not from filters or decorative texture.

## Layout

- Use a responsive upper/lower diptych for landscape or square sources.
- Use a left/right diptych for portrait sources unless the user requests another layout.
- Preserve the full photograph at its original aspect ratio and give the abstract field 1.10–1.60 times the photograph's corresponding displayed dimension.
- Use abstract-only output only when explicitly requested.
- Keep divisions straight and unornamented.
- Keep the motif around center or lower-center at 25–50% of panel width; allow up to 60% for wide silhouettes, repeated populations, or framing systems. Leave 65–85% empty.
- Avoid borders, shadows, cards, frames, collage effects, oversized motifs, and decorative corner filling.

## Source-to-mark mapping

- Mass or field -> one clean flat block or quiet plane.
- Compact object -> dot, circle, pill, short line, or tiny silhouette.
- Horizon or boundary -> one thin line.
- Direction or motion -> taper, streak, aligned bars, or directional sequence.
- Repeated objects -> repeated modules with source spacing and scale hierarchy.
- Radial structure -> partial arc plus selected spokes and nodes.
- Enclosure or occlusion -> nested or overlapping shapes without completing hidden content.
- Reflection or shadow -> shortened, lighter echo aligned to its source.
- Close portrait -> detached asymmetric recognition cues; omit a complete face or head outline.
- Framing architecture or landscape -> detached edge masses that preserve left-right weight while leaving the center open.

Use one primary motif family and at most two supporting families. Preserve source asymmetry and irregular spacing.

## Surface mode

Use **CLEAN only**.

- Preserve the original photograph's exposure, white balance, saturation, black level, highlight brightness, local contrast, sharpness, detail, and noise profile.
- Add no film grain, paper grain, sensor noise, haze, bloom, vignette, faded blacks, color cast, softened highlights, or global grading.
- Use a uniform light neutral-ivory lower field near `#F3F0E8`.
- Render clean matte shapes with controlled but subtly organic contours when structurally appropriate. Keep the field perfectly clean and any variation inside marks imperceptible at normal viewing size.
- Generate the abstract panel as a temporary local asset, then run `scripts/finalize_artwork.py` to compose and verify the only deliverable file. Never return or display the temporary panel.

## Color

- Extract 3–5 color roles from the photograph.
- Preserve source saturation and luminance relationships.
- Slightly prefer assigning different sampled color roles to different meaningful marks when this improves distinction.
- Use 2–3 restrained accent roles when the source genuinely contains them; keep their approximate dominance subordinate to the primary structure.
- Allow a small saturated accent only when present in the source.
- Keep a monochrome or narrowly colored source correspondingly restrained; never add variety merely to make the abstraction colorful.
- Avoid invented neon, rainbow palettes, glossy gradients, and global muting.
- Use neutral ivory near `#F3F0E8`; do not warm it into aged paper.

## Mark-making

- Prefer clean matte flat fills, hairline graphite or ink lines, small dots, and short bars.
- Use soft blur or translucent streaks only when the source itself contains blur, rain, glow, or defocus.
- Avoid thick paint, watercolor blooms, torn paper, tape, embossing, stains, and 3D depth.

## Photographic treatment

Never send the photographic panel through generative editing. Pass the original file to `finalize_artwork.py`; preserve its full frame and aspect ratio and permit only proportional resize. Do not crop or alter exposure, white balance, saturation, contrast, sharpness, grain, content, or time of day.

## Microtype

- Place exact `NO. 00X` in extremely small, widely tracked, light-gray monospaced type at the upper-right of the lower panel.
- Add exactly two tiny lines in another empty corner: factual `DD MON YYYY`, then a 1–3 word uppercase English atmosphere phrase derived from the image.
- Add the three text items only through deterministic finalization. Add no camera data, coordinates, captions, titles, place names, signatures, color swatches, `FRAME`, `STUDY`, or extra metadata.

## Quality checklist

- Every major abstract mark maps to an observable source fact.
- The motif occupies its planned 25–50% envelope, up to 60% only for structurally wide sources, and empty space occupies 65–85%.
- The palette comes from the source and retains its luminance relationships.
- Distinct accent colors encode different source facts rather than decorating repeated versions of the same mark.
- Required archive text is exact, tiny, and peripheral.
- Side-by-side comparison shows no new grain, speckling, darkening, warming, graying, desaturation, softness, highlight loss, or compression in the photographic panel.
- CLEAN output uses an even neutral-ivory field without visible paper noise, stains, or mottling.
- Surface style never overrides source structure.

## Reference selection

Read `structural-reference-index.md` and inspect 2–4 structurally relevant images from all 19. Copy only their relationship logic. Ignore obsolete paper texture, grading, text systems, color swatches, numbering, and canvas proportions.
