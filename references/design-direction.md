# Design direction

Read when creating a new social image or helping a non-designer choose its visual style. Build the image with HTML, CSS, SVG, Canvas and JavaScript; do not call generative image models. Keep the work focused on image design and PNG output, not caption writing or campaign generation. Do not impose PLR branding, a fixed niche, or a fixed batch size.

## Ask only what changes the image

Reuse details already supplied. Collect these in one short message, offering everyday choices rather than design jargon:

- Purpose and exact on-image content: “What should this image do, and what words must appear?” Preserve supplied wording; flag missing content instead of inventing claims.
- Size: exact width × height in pixels, or platform and placement (feed, story, cover, etc.). A platform name alone may be ambiguous; clarify the placement. Confirm the chosen dimensions, and verify current specifications only if needed.
- Visual preferences: existing colors, fonts, reference images, “clean or playful,” and any must-keep or avoid details. Ask whether there are licensed logos or photos to include; they are optional.
- Quantity: one image or content variations, and which fields change. Use the requested count, not a preset batch limit.

Do not require an exhaustive brand questionnaire. If the brief is complete, start designing. If only minor choices are missing, state sensible defaults and proceed.

## Offer a small, coherent choice

Only when preferences are missing, recommend two or three directions tailored to the purpose. Give each a plain-English name, color combination, type treatment and one visual motif. Recommend one and briefly explain why. For example:

| Direction | Explain it simply |
| --- | --- |
| Clear and trustworthy | Warm white, dark navy and one teal accent; a bold, easy-to-read sans-serif heading; simple line icons and plenty of open space. Good for a checklist or announcement. |
| Warm and thoughtful | Cream, charcoal and muted terracotta; a readable serif heading with a plain sans-serif body; thin botanical or geometric outlines. Good for a reflective quote. |
| Bold and energetic | Deep charcoal, white and a bright lime accent; a heavy heading; large circles or angled blocks. Good for a short event or offer message. |

These are examples, not locked templates. Honor an existing preference instead of replacing it with a menu of alternatives. Avoid combining unrelated fonts, textures and effects just because they are available.

## Use a code-only visual vocabulary

Use CSS for panels, grids, borders, gradients, shadows and controlled layering; SVG for icons, paths, line art, geometric illustrations and repeated motifs; Canvas or seeded JavaScript for dots, grain, halftone, waves and other reproducible patterns. Keep decorative detail subordinate to the message. Do not promise photographic realism, complex painterly artwork or faithful hand illustration from simple primitives.

Use coded artwork by default. Include user-supplied licensed photos or logos only when requested or approved, and disclose them as placed external assets—not “drawn by code.” Never use a flattened reference screenshot as a whole-image background and call it a recreation.

## Make typography and color work on a phone

Limit type families and establish a clear heading/body/label hierarchy. Inspect the rendered image at a realistic phone viewing size, not only at full resolution. Check line breaks, padding, cramped labels and contrast over every background region; do not rely on color alone to distinguish information. Aim for at least 4.5:1 contrast for ordinary text and 3:1 for large text, while still checking visual legibility. Avoid tiny disclaimers, excessive all-caps body copy and decorative fonts for long passages.

Use an exact font name only when confirmed by supplied files, reliable metadata or the user's stated specification. Otherwise describe the characteristics and propose an explicitly labeled close match. Do not invent font identity from appearance. Check font and icon licenses, including embedding and redistribution permissions; use local or embedded permitted assets for reliable rendering. Wait for fonts and placed assets to load before export.

## Approve and scale

Render one sample at the exact pixel dimensions, inspect it at full resolution and phone size, and revise the visual direction before scaling. Separate fixed design tokens from variable content. Test long and short text before batch PNG export; disclose any necessary wording or layout change rather than silently shrinking everything. For a new aspect ratio, recompose the hierarchy and spacing—do not stretch the original image.
