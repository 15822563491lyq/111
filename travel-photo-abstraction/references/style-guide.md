# Style Guide

## Visual thesis

Pair an observed moment with a compressed visual model. Recognition must come from preserved variables—shape, count, position, scale, direction, depth, rhythm, overlap, and negative space—not from filters or decorative texture.

## Layout

- Default to a portrait 4:5 horizontal diptych: photograph above, visibly larger abstract field below.
- Use a vertical diptych only when the source composition clearly benefits.
- Use abstract-only output only when explicitly requested.
- Keep divisions straight and unornamented.
- Keep the motif around center or lower-center at 25–40% of panel width and 15–30% of panel area, leaving 70–85% empty.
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
- Render clean matte shapes with crisp controlled edges. Any organic variation must remain imperceptible at normal viewing size.
- Generate the lower panel separately, then compose it with the original photograph using `scripts/compose_artwork.py`.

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

Never send the photographic panel through generative editing. Use the original file in `compose_artwork.py`; permit only geometric crop/resize needed for the final 4:5 canvas. Do not alter exposure, white balance, saturation, contrast, sharpness, grain, content, or time of day.

## Microtype

- Place exact `NO. 00X` in extremely small, widely tracked, light-gray monospaced type at the upper-right of the lower panel.
- Add exactly two tiny lines in another empty corner: factual `DD MON YYYY`, then a 1–3 word uppercase English atmosphere phrase derived from the image.
- Add the three text items only through `compose_artwork.py`. Add no camera data, coordinates, captions, titles, place names, signatures, color swatches, `FRAME`, `STUDY`, or extra metadata.

## Quality checklist

- Every major abstract mark maps to an observable source fact.
- The motif occupies 25–40% of panel width and empty space occupies 70–85%.
- The palette comes from the source and retains its luminance relationships.
- Distinct accent colors encode different source facts rather than decorating repeated versions of the same mark.
- Required archive text is exact, tiny, and peripheral.
- Side-by-side comparison shows no new grain, speckling, darkening, warming, graying, desaturation, softness, highlight loss, or compression in the photographic panel.
- CLEAN output uses an even neutral-ivory field without visible paper noise, stains, or mottling.
- Surface style never overrides source structure.

## Reference selection

Read `clean-reference-index.md` and inspect only its two canonical CLEAN images. Never load other bundled `memory-reference-*` files during generation; they are legacy artifacts with obsolete ARCHIVAL surfaces, text systems, duplicates, or proportions.
