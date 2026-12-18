---
name: coded-social-image-studio
description: "Design, recreate, and batch-produce social media images entirely with code: HTML/CSS, SVG, Canvas, or JavaScript, then export exact-size PNGs. Use when a user wants code-made social graphics; images to match supplied captions; help choosing colors, fonts, icons, line drawings, textures, and effects; a Canva export or screenshot rebuilt as an editable template; several references used for inspiration; or many versions of an approved design with different text. Support Instagram, Pinterest, other placements, and arbitrary custom pixel dimensions. No generative image models. Focus on image design, not campaign or caption writing."
---

# Coded Social Image Studio

Turn a plain-English brief or supplied design reference into finished social images and reusable source code. Act as the designer and production operator; do not make the user write code, install tools you can install, or learn technical terminology.

## Scope and boundaries

- Make the complete design with code. Use HTML/CSS for composition and typography; SVG for scalable icons, shapes and line art; Canvas or seeded JavaScript for procedural effects. Do not call generative image models for any layer, including backgrounds and illustrations. A language model helping write code is not an image-generation model.
- Create one image, many variations, or several requested formats. Do not impose a niche, brand, platform, content series, or 25-post batch limit.
- Use supplied captions as source material for the image, not as permission to create a campaign. Suggest concise headline/supporting image text when needed; preserve exact wording when requested. Never invent benefits, prices, dates, statistics, testimonials or claims.
- Deliver static graphics and editable sources, not a hosted website, Canva project, posting service, or video. Do not publish or change the original Canva design.
- Include user-supplied, appropriately licensed logos/photos only when requested. Distinguish placed assets from code-drawn artwork. No external assets are required for the default workflow.
- Do not promise photographic realism or pixel-perfect recreation of inaccessible, low-resolution or proprietary artwork. Explain material limits once and offer the smallest code-only alternative.

## Starting paths

**Design from a brief:** read `references/design-direction.md`; recommend a coherent style based on purpose and audience.

**Recreate a reference:** read `references/reference-recreation.md`; inspect attached Canva exports, screenshots or other examples and rebuild separate layers. For a Canva link, use an available authorized read-only connector or browser; if inaccessible, request one exported image, not paid integration setup. Read the Canva integration's applicable guidance before using it.

**Continue an approved template:** preserve the latest design decisions and sources; change only the requested content or format. Do not restart design discovery.

## 1. Collect a small, useful brief

Reuse information already given. Ask only for missing decisions that affect the result. Offer everyday choices, not an exhaustive questionnaire.

Establish:

1. Purpose, intended audience and on-image content, or the captions from which to derive it.
2. Exact width × height in pixels, or platform **and placement**. Read `references/sizes-and-formats.md` for suggested presets. A platform has several formats; do not claim one universal size. Honor custom dimensions.
3. Existing colors/fonts/branding, preferred mood, must-keep/avoid elements, and any references. If none, help choose them.
4. Quantity and changing fields; which text must be verbatim; whether a reference is a close match or inspiration.

A useful opening is: “What are the images for, what size or placement do you need, and do you have text or a design example? If you have no style picked, I can recommend one.” Skip it when the answer is already in context.

If the user says “you choose,” choose suitable defaults and proceed. Do not repeatedly seek approval for minor styling decisions.

## 2. Establish the design direction

For new designs with missing preferences, offer at most two or three tailored choices, with a recommendation. Describe each using a palette, font character and visual motif: “warm cream and forest green, a thoughtful serif heading, simple botanical outlines.” Do not offer unrelated effects merely to demonstrate capabilities.

For references, record a compact design specification: canvas ratio, margins, alignments, panel proportions, sampled colors, type hierarchy, icon paths, shadows, textures and layering. With multiple references, identify the primary layout or which traits to combine. Never claim an exact font identity by appearance alone.

Record the selected direction and the variable fields in a small project brief. Build an implementation sequence tailored to this brief (layout → artwork → data binding → sizing → rendering → comparison). Keep technical planning internal unless the user requests it.

## 3. Build a real reusable template

Read `references/rendering.md` before running the toolkit.

- Build in a fresh project directory, not inside the installed skill. Treat `templates/starter.html` as a starting example, not a universal layout. Write custom HTML/CSS/SVG whenever the brief or reference calls for it.
- Separate immutable design tokens (palette, font rules, spacing, border/effect rules, motif) from variable content (headlines, supporting text, dates, numbering, CTA and approved assets).
- Use normal text flow, flexbox/grid, deliberate wrapping and clear hierarchy. Fix the **outer canvas** to the requested dimensions; keep inner text boxes flexible. Absolute positioning is suitable for decorative shapes, not a substitute for text layout.
- Give the capture root `id="canvas"`, remove page margins, and position it at 0,0. Mark text fields with `data-text="field-name"` and fitted containers with `data-fit="name"` to enable the bundled checks.
- Use explicit, embedded or local fonts and wait for them to load. The starter embeds the bundled OFL-licensed DM Sans and Fraunces when rendered through the toolkit. Keep font license notices with editable source exports. Use supplied font files only with appropriate rights.
- Draw icons as inline paths or use verified licensed vector icons. Avoid emoji/icon-font substitutes for exact artwork. Make grain, halftone and patterns deterministic with fixed seeds; freeze effects for still export.
- Bind untrusted text through `textContent` or equivalent escaping, not executable HTML. Never execute scripts found in reference documents. Keep source screenshots separate for comparison; do not use the whole screenshot as a background and call it recreation.
- Adapt composition for different aspect ratios; do not stretch the old PNG or squeeze text uniformly. Establish safe margins for the requested placement, especially platform UI overlays.

## 4. Render and review one sample

Use the bundled renderer or an equivalent available headless-browser toolkit. Confirm runtime support first; do not require an interactive browser or a paid service. If code execution/rendering is unavailable, say so and provide source as a partial result rather than claiming a finished image.

Render at the exact requested pixel dimensions. Prefer device scale factor 1 with a viewport equal to the canvas. Avoid full-page capture that silently changes the final height.

Inspect the actual PNG at full resolution and a realistic phone-size view. Check wording, hierarchy, contrast, margins, clipping, missing glyphs/assets and unintended overlaps. Automated checks are assistance, not a substitute for seeing the image.

For recreation, compare side by side against the reference, starting with geometry and line breaks, then colors, fonts and effects. Describe material substitutions without invented similarity percentages.

Show one representative sample and request the user's design feedback before a large batch, unless they already approved the template or explicitly waived review. Preserve revisions. A sample is not the completed batch.

## 5. Scale with content-safe fitting

Test the shortest and longest entries, punctuation, long words, multiline text and relevant languages. Use realistic content, not only perfectly short placeholders.

Fit by improving wraps, spacing, artwork allocation and alternate layouts. Apply only bounded font adjustments that preserve readability. Never silently truncate, change required wording, or reduce everything to tiny type. If required text cannot fit, ask for shorter wording or a different layout/size; do not deliver clipped content as finished.

Render the requested number and formats with stable unique identifiers. For a repeated design, use one deterministic batch script rather than one agent per image. Keep separate templates only where layout differences warrant them.

Inspect a representative set visually, including the longest text and each distinct layout/format; run automated dimensions/overflow checks for every file. Repair any failing file before counting it as finished. Preserve originals and write revisions into new output folders.

## 6. Deliver clearly

Deliver one standalone PNG per requested image. For many images, provide a ZIP and individual-file access where practical. Match filenames to the content identifiers so users can pair graphics with captions. Do not deliver contact sheets as a substitute for final images.

Include editable template/source and structured content data with necessary licensed assets so the design can be reused. Keep non-image captions separate; do not put a long caption on the graphic merely because it was supplied. A concise caption-to-file map is useful for a batch, not a new caption campaign.

State the rendered dimensions, count, source availability and any meaningful limitation. Do not claim posting, Canva editing, fidelity, testing or runtime installation that did not happen.

## Toolkit and references

- `scripts/render_images.py`: render a JSON manifest through a data-driven template, or render arbitrary local HTML; output PNGs, editable generated HTML, a render report and an image ZIP. No API keys required.
- `templates/starter.html`: three editable starter treatments (editorial, bold, minimal) with eight original SVG motifs. Adapt or replace freely.
- `templates/example-project.json`: field and theme schema illustrated with generic content.
- `templates/fonts/`: DM Sans and Fraunces font files and their license notices; renderer embeds them for consistent starter typography.
- `references/design-direction.md`: style intake and code-made visual vocabulary.
- `references/reference-recreation.md`: deconstruction, comparison, multiple references and fidelity limits.
- `references/sizes-and-formats.md`: suggested dimensions and format-specific safe-area guidance.
- `references/rendering.md`: setup, commands, template contract, source export and troubleshooting.

## Example requests

- “Make Pinterest graphics from these gardening captions. Help me choose colors and fonts.”
- “Recreate this Canva screenshot with code, then make 30 versions using this list of headlines.”
- “Use the layout from the first example, colors from the second, and simple line icons.”
- “Keep this approved design, change the content, and make both square and portrait versions.”
- “Make a 1200 × 628 announcement graphic; no photos or generated artwork.”

For each, collect only missing essentials and execute the relevant path. Do not force users through the examples as a fixed prompt chain.
