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

## Surface modes

Use **CLEAN** unless the user explicitly requests another treatment.

### CLEAN — default

- Preserve the original photograph's exposure, white balance, saturation, black level, highlight brightness, local contrast, sharpness, detail, and noise profile.
- Add no film grain, paper grain, sensor noise, haze, bloom, vignette, faded blacks, color cast, softened highlights, or global grading.
- Use a uniform light neutral-ivory lower field near `#F3F0E8`.
- Render clean matte shapes with crisp controlled edges. Any organic variation must remain imperceptible at normal viewing size.
- Restart every revision from the original photograph.

### ARCHIVAL — explicit opt-in only

- Enable only when the user asks for grain, film, aged paper, fading, or archival texture.
- Apply texture to the lower panel by default. Grade the photograph only when explicitly requested.
- Keep texture subtle and prevent visible speckles in flat areas.
- Never use a generated derivative as the next source.

## Color

- Extract 3–5 color roles from the photograph.
- Preserve source saturation and luminance relationships.
- Slightly prefer assigning different sampled color roles to different meaningful marks when this improves distinction.
- Use 2–3 restrained accent roles when the source genuinely contains them; keep their approximate dominance subordinate to the primary structure.
- Allow a small saturated accent only when present in the source.
- Keep a monochrome or narrowly colored source correspondingly restrained; never add variety merely to make the abstraction colorful.
- Avoid invented neon, rainbow palettes, glossy gradients, and global muting.
- Reserve warm ivory, bone, or aged white for explicit ARCHIVAL mode.

## Mark-making

- Prefer clean matte flat fills, hairline graphite or ink lines, small dots, and short bars.
- Use soft blur or translucent streaks only when the source itself contains blur, rain, glow, or defocus.
- Avoid thick paint, watercolor blooms, torn paper, tape, embossing, stains, and 3D depth.

## Photographic treatment

Preserve the original photograph pixel-clean and color-faithful. Do not make it darker, warmer, flatter, softer, noisier, or less saturated. Do not manufacture flares, change time of day, relocate subjects, or invent landmarks. Recursive editing of generated outputs is prohibited by default because it compounds grain and tonal drift.

## Archival microtype

- Place exact `NO. 00X` in extremely small, widely tracked, light-gray monospaced type at the upper-right of the lower panel.
- Add exactly two tiny lines in another empty corner: factual `DD MON YYYY`, then a 1–3 word uppercase English atmosphere phrase derived from the image.
- Add no camera data, coordinates, captions, titles, place names, signatures, or extra metadata unless explicitly supplied and requested.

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

The bundled reference library is the complete set of `assets/style-references/memory-reference-*` images. Inspect only the 2–4 examples most structurally relevant to the current source. Use them for layout and source-to-mark logic, not for grain, color grading, paper texture, or tonal treatment. Reference surfaces are non-binding; CLEAN mode overrides their aged or noisy appearance. If no matching bundled files are available, report an incomplete installation and do not improvise a substitute visual style.
