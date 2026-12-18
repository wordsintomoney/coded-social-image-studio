# Rendering and reusable source

Read before implementing or rendering. This is a static-image production workflow, not a hosted app. Use available coding tools; the bundled script is a tested starting route, not a restriction to one language. A headless browser is separate from an interactive browser: lack of a browser UI does not by itself prevent local rendering.

## Runtime

The bundled renderer needs Python 3.10+ and Playwright with a usable Chromium browser. No API keys, image-generation credits, Canva account or public hosting are required. Install tools yourself when the execution environment permits; do not send users to paid services as a first step.

Check imports and browser availability before installing. If needed, create a task-local environment outside the skill:

```bash
python3 -m venv /absolute/project/.venv
/absolute/project/.venv/bin/python -m pip install playwright
/absolute/project/.venv/bin/python -m playwright install chromium
```

On Windows, use the environment's `Scripts/python.exe`. An existing system Chromium is also supported via `--browser /path/to/chromium` or `SOCIAL_CHROMIUM_PATH`. The script tries the managed Playwright browser and then available system Chromium executables. Do not automatically bypass browser sandboxing to fix a launch error; diagnose missing binaries/dependencies and use the authorized route.

If this runtime is unavailable, use a working local Puppeteer/Playwright equivalent with the same capture and validation contract. Do not claim success without an actual image. A code-only chat environment can receive the source and instructions as a clearly partial result.

## Data-driven starter route

Locate this skill's root and use actual absolute paths in executed commands. Copy the example manifest into a fresh project and modify it for the user's brief; do not edit installed skill assets.

Sample:

```bash
python3 <skill-root>/scripts/render_images.py \
  --manifest /absolute/project/project.json \
  --output-dir /absolute/project/sample-01 \
  --limit 1
```

After sample approval, or when approval was already granted/waived:

```bash
python3 <skill-root>/scripts/render_images.py \
  --manifest /absolute/project/project.json \
  --output-dir /absolute/project/batch-01
```

`--limit` renders the first N entries only. Do not call the sample a complete batch. Use fresh output folders for revisions. `--overwrite` is available only for explicit replacement of generated outputs; it is not needed for normal revisions.

### Manifest contract

- `canvas`: required integer `width` and `height`, in pixels. The bundled renderer accepts 64–8192 each; this is an implementation guardrail, not a social-platform limit. For an unusually large legitimate canvas, adapt the tooling within the environment's capabilities.
- `theme`: optional design tokens. Starter `layout` accepts `editorial`, `bold` or `minimal`. `palette` accepts `bg`, `ink`, `accent`, `panel` as CSS colors. `fonts` accepts CSS family lists in `display` and `body`; only choose fonts actually loaded. `headlineScale` optionally changes headline size as a fraction of the shorter canvas dimension, bounded 0.045–0.13. Prefer layout correction rather than tiny type.
- `posts`: nonempty array. Use unique `id` values consisting of letters, digits, underscores or hyphens; stable numbers are convenient. Never use paths as identifiers.
- Starter fields: `label`, `number`, `kicker`, `headline`, `body`, `points` (array), `brand`, `cta`, `icon`, optional per-post `theme`, `language`, `direction`. Omitted/empty optional fields are hidden. Main image text belongs in these fields, not a full off-image caption.
- Starter icons: `sprout`, `bulb`, `target`, `chart`, `book`, `spark`, `chat`, `coffee`, or `none`. An omitted icon uses `spark`. These are original SVG paths, not generated image assets. Add custom vectors freely rather than forcing every purpose into eight icons.
- Per-post theme values override shared values; palette values merge by key. A batch may demonstrate several layouts, but a real approved series should keep its selected design consistent unless requested otherwise.

The starter embeds DM Sans and Fraunces from the bundled fonts. Fonts and font licenses come from the Google Fonts repository, under the family-specific SIL Open Font License notices in `templates/fonts/`. The names `StudioSans` and `StudioSerif` are CSS aliases for the unmodified font files, not renamed distributed font families. These fonts do not cover every script; load appropriate permitted fonts for other languages, test glyphs and RTL layout, and never substitute missing-glyph boxes.

Raw `starter.html` is a **template**, not a ready-to-open design: the renderer replaces data/font markers and produces real, standalone HTML files in `html/`. For another format, change the manifest canvas and review a new sample. The starter's landscape adjustment is a convenience, not a promise to fit every content length at every ratio.

## Custom and reference-derived templates

For reference recreation, usually write a fresh template, not a recolored starter. Use accurate geometry and independently coded layers. Build the immutable design once and put variable content in a manifest.

Use one `__SOCIAL_DATA_JSON__` marker in a JSON data script and parse it; assign text safely:

```html
<script type="application/json" id="social-data">__SOCIAL_DATA_JSON__</script>
<script>
const data = JSON.parse(document.getElementById('social-data').textContent);
const canvas = document.getElementById('canvas');
canvas.style.width = data.canvas.width + 'px';
canvas.style.height = data.canvas.height + 'px';
document.querySelector('[data-text="headline"]').textContent = data.headline;
</script>
```

Use `--template /absolute/project/reference-template.html` with `--manifest`. Custom fields remain available in the data object. The renderer safely serializes data so text such as `</script>` stays text. Only use agent-authored or inspected source; the template is executable code, unlike untrusted reference content.

For the bundled fonts in a custom template, use `__SOCIAL_SANS_FONT__` and `__SOCIAL_SERIF_FONT__` as `@font-face` source URLs; the renderer embeds them. Embed other permitted fonts/images as data URLs, or reference local assets using absolute `file:` URLs during testing. Make delivered HTML portable by embedding assets or bundling them with corrected relative paths. The renderer does not automatically discover and package arbitrary custom external assets.

For an already complete local HTML file:

```bash
python3 <skill-root>/scripts/render_images.py \
  --html /absolute/project/reference-rebuild.html \
  --width 1080 --height 1350 \
  --output-dir /absolute/project/reference-sample
```

Default capture root is `#canvas`; change with `--selector` if necessary. Require exactly one root, at viewport origin 0,0, with the requested width/height. The HTML route renders the original file location so relative local assets can load; a copy is included in output sources. That copy is only self-contained if assets are embedded or separately packaged by the agent.

## Capture and validation contract

Use device scale factor 1 and viewport equal to target pixels. Capture the viewport, not a full scrollable page. Wait for document loading, fonts, image decoding and layout frames; freeze CSS animations/transitions. For asynchronous Canvas/WebGL/custom rendering, explicitly wait for its ready flag before capture—extend the script if needed. Default requests to remote HTTP assets are blocked; prefer embedded/local assets. `--allow-network` can permit necessary trusted external fonts/assets, but ensure successful loading and portability before delivery.

The report checks every rendered file for canvas size/origin, actual PNG dimensions, JavaScript failures, image-load failures, and marked text/container overflow and overlaps. Mark text with unique `data-text` fields and fitted containers with `data-fit`. The automated geometry checks do **not** establish contrast, font identity, full glyph coverage, optical quality or reference fidelity. Visually inspect actual PNGs, including the longest text and each distinct layout/format.

Exit code 0 means automated checks passed, **not** that visual approval or publishing happened. Exit code 2 means one or more images failed checks; code 1 means an input/runtime error. On failure, inspect `render-report.json`, fix the template/data responsibly and rerender to a fresh folder. Do not silently remove failed posts from a promised batch.

## Output files

- `png/post-<id>.png`: full-resolution final image, or a debug render if checks failed.
- `html/post-<id>.html`: editable generated HTML; starter output embeds its fonts.
- `project.json` and `template.html`: structured input and raw source template, in manifest mode.
- `render-report.json`: per-file machine checks and actual rendered text.
- `images.zip`: only PNGs that passed automated checks. Verify its count against the promised count before delivery; visually inspect first.
- `sources.zip`: generated HTML, input/template when available, renderer, bundled font files/license notices, and a `RUN.md` with rerun instructions. Manifest-mode exports include `templates/starter.html` so the renderer's default path works after extraction. Verify and include any additional custom asset files/licenses yourself.

Pair filenames with supplied captions using the same identifiers. Keep caption mapping outside the image. Deliver only approved/verified final output, not debug files. State any missing posts or known limitations honestly.

## Troubleshooting

- **Missing Playwright/browser:** install in a task-local environment or use an available supported equivalent; do not loop on the same failed executable.
- **Font or photo missing:** verify file paths, font loading and licenses; embed permitted assets for portability. Do not conceal a fallback font.
- **Too much text:** revise wrapping/layout/art allocation; request shorter text only when genuinely necessary. Never truncate required wording or present clipped content as complete.
- **Unexpected PNG size:** check viewport, device scale factor and full-page capture. Do not resize a broken render to disguise an incorrect canvas.
- **Different aspect ratio:** recompose and inspect rather than stretch/crop the prior design.
- **Inaccessible Canva link:** use the user's attached export/screenshot or request just that export. Do not modify Canva or require a subscription to reproduce a supplied reference.

Verified documentation: [Playwright screenshots](https://playwright.dev/python/docs/screenshots), [Google Fonts files and licensing](https://github.com/google/fonts). Recheck API details when adapting to another installed version.
