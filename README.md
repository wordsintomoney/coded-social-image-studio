# Coded Social Image Studio

**Turn a plain-English brief or a design reference into reusable social graphics—made entirely with code, not an image-generation model.**

This agent skill helps people design social post images with HTML/CSS, SVG, Canvas, and JavaScript, then export correctly sized PNG files. Start from an idea, supplied captions, or a Canva export or screenshot. Approve a sample, then reuse the design with different content.

## Download the skill

### For Manus users

**[Download coded-social-image-studio.skill](https://github.com/wordsintomoney/coded-social-image-studio/releases/latest/download/coded-social-image-studio.skill)**

1. Download the `.skill` file above.
2. Attach it in a Manus chat and ask Manus to help you add the skill.
3. Choose **Add to my skills** when Manus offers the skill card.
4. Tell the skill what your images are for, the dimensions or platform placement, and the content or reference you want to use.

If the release download is unavailable, [download the same package directly from this repository](https://github.com/wordsintomoney/coded-social-image-studio/raw/refs/heads/main/downloads/coded-social-image-studio.skill).

You can also download the complete source with **Code → Download ZIP** or clone the repository. Other agents with skill-file support can use `SKILL.md` and its companion folders according to their own installation conventions; rendering requires a code-execution environment.

## What it does

- **Design from a brief.** Get help choosing colors, font pairings, layouts, icons, line drawings, patterns, and effects without knowing design terminology.
- **Recreate a reference.** Rebuild the separate layers of a supplied Canva export, screenshot, or other example as editable code. Use several examples for inspiration or choose one to match closely.
- **Use the dimensions you need.** Work with Instagram, Pinterest, other placements, or custom pixel dimensions. Recompose for another aspect ratio instead of stretching the image.
- **Produce variations at scale.** Separate the design from headlines, supporting text, numbering, and other changing fields. No fixed niche or batch size.
- **Review before scaling.** Render a real sample, make changes, then produce the batch after the design is approved.
- **Keep reusable files.** Export PNGs, editable HTML, structured content, source archives, and machine-check reports.

The focus is **image design and production**, not writing a caption campaign or automatically publishing posts.

## Example requests

> Make Pinterest images from these gardening captions. I have no brand colors or fonts yet—help me choose a look.

> Recreate this Canva screenshot with code, then make 30 versions using these headlines. Keep the colors, border, and logo placement.

> Use the layout from my first example and the colors from my second. Make a 1080 × 1350 sample before producing the batch.

> Keep this approved design, change the content, and make square and landscape versions.

## Starter examples

These are actual code-rendered starter examples, not generated-image assets. They show three starting treatments; the skill is not limited to these styles or these topics.

| Editorial | Bold | Minimal |
| --- | --- | --- |
| ![Warm editorial graphic with a coded botanical illustration](examples/editorial.png) | ![Bold dark graphic with a coded lightbulb illustration](examples/bold.png) | ![Minimal blue graphic with a coded target illustration](examples/minimal.png) |

## Run the renderer directly

The agent can handle this workflow for you. These steps are for people who want to run the included toolkit themselves.

Requires **Python 3.10+**, **Playwright**, and **Chromium**. No API keys, image-generation service, Canva subscription, or public hosting are required. Your agent platform may have its own usage charges.

```bash
git clone https://github.com/wordsintomoney/coded-social-image-studio.git
cd coded-social-image-studio
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python -m playwright install chromium

# Render one sample using the included example content.
python scripts/render_images.py \
  --manifest templates/example-project.json \
  --output-dir output/sample-01 \
  --limit 1

# Render all example entries into a fresh output directory.
python scripts/render_images.py \
  --manifest templates/example-project.json \
  --output-dir output/batch-01
```

On Windows, activate the environment with `.venv\Scripts\Activate.ps1` in PowerShell instead of the `source` command. An existing Chromium executable can be selected with `--browser PATH`.

Copy and edit `templates/example-project.json` for your own content and dimensions. Use a custom template with `--template path/to/template.html`, or render an already complete local HTML file with `--html`, `--width`, and `--height`. See [the rendering guide](references/rendering.md) for the data schema, asset handling, commands, and troubleshooting.

### Output

The renderer produces individual PNGs, editable HTML, `images.zip`, `sources.zip`, and `render-report.json`. Data-driven source archives include rerun instructions, the renderer, the template, and bundled fonts.

Automated checks cover dimensions and common layout/asset failures. They do not replace visually inspecting the PNGs. Failed renders are excluded from the image ZIP; check the report and the expected image count before delivery.

## Repository contents

```text
SKILL.md                         Agent instructions and workflow
scripts/render_images.py         HTML-to-PNG rendering toolkit
references/                      Design, reference, size, and rendering guidance
templates/starter.html           Editable example template
templates/example-project.json   Example content and theme data
templates/fonts/                 Bundled fonts and their license notices
downloads/                       Ready-to-import .skill package
examples/                        Code-rendered sample PNGs
```

## Practical limits

Reference recreation aims for a close, editable match—not guaranteed pixel-perfect identity. Unknown fonts, low-resolution screenshots, missing photos, and proprietary illustrations can require supplied assets or an explained substitute. The skill does not edit the original Canva design, and it does not need a Canva connection to work from an exported image.

All default artwork is coded. User-supplied licensed photos or logos can be placed when requested, but those assets are identified as supplied material rather than code-drawn artwork. No generative image model is used for the design layers.

Bundled **DM Sans** and **Fraunces** fonts retain their family-specific SIL Open Font License notices in `templates/fonts/`. Keep those notices with redistributed font files. Other supplied assets remain subject to their own rights and licenses.
