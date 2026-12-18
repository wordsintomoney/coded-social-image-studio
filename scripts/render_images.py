#!/usr/bin/env python3
"""Render local, code-made social graphics. Requires Python 3.10+ and Playwright.

Manifest mode builds editable HTML from a template containing __SOCIAL_DATA_JSON__.
HTML mode renders an arbitrary local page with one #canvas or .social-card root.
No generation APIs, accounts, keys, or hosted application are required.
"""
from __future__ import annotations

import argparse
import base64
import json
import os
from pathlib import Path
import re
import shutil
import struct
import sys
import zipfile

ROOT = Path(__file__).resolve().parents[1]
MARKER = '__SOCIAL_DATA_JSON__'

CHECK_JS = r"""({selector, width, height}) => {
  const root = document.querySelector(selector), r = root.getBoundingClientRect();
  const failures = [], warnings = [], textBoxes = [];
  const inside = b => b.left >= r.left-1 && b.top >= r.top-1 && b.right <= r.right+1 && b.bottom <= r.bottom+1;
  if (Math.abs(r.width-width)>0.1 || Math.abs(r.height-height)>0.1) failures.push('Canvas size differs from requested dimensions');
  for (const e of root.querySelectorAll('[data-fit], [data-text]')) {
    const s = getComputedStyle(e), b = e.getBoundingClientRect();
    if (s.display==='none' || s.visibility==='hidden' || !b.width || !b.height) continue;
    const name = e.getAttribute('data-text') || e.getAttribute('data-fit') || e.tagName;
    const clips = ['hidden','clip','auto','scroll'].includes(s.overflowX) || ['hidden','clip','auto','scroll'].includes(s.overflowY);
    if ((e.hasAttribute('data-fit') || clips) && (e.scrollWidth>e.clientWidth+2 || e.scrollHeight>e.clientHeight+2)) failures.push(name+': internal overflow');
    if (!inside(b)) failures.push(name+': outside canvas');
    if (e.hasAttribute('data-text') && e.textContent.trim()) {
      const range = document.createRange(); range.selectNodeContents(e);
      for (const line of range.getClientRects()) {
        if (!inside(line) || line.right>b.right+2 || line.left<b.left-2 || (clips && (line.bottom>b.bottom+2 || line.top<b.top-2)))
          failures.push(name+': text extends beyond its box');
      }
      const glyph = range.getBoundingClientRect();
      textBoxes.push({name,left:glyph.left,top:glyph.top,right:glyph.right,bottom:glyph.bottom});
    }
  }
  for (let i=0;i<textBoxes.length;i++) for(let j=i+1;j<textBoxes.length;j++) {
    const a=textBoxes[i],b=textBoxes[j];
    if (Math.min(a.right,b.right)-Math.max(a.left,b.left)>2 && Math.min(a.bottom,b.bottom)-Math.max(a.top,b.top)>2)
      failures.push(a.name+' overlaps '+b.name);
  }
  for (const img of root.querySelectorAll('img')) if (!img.complete || !img.naturalWidth) failures.push('An image asset did not load');
  if (!root.querySelector('[data-text]')) warnings.push('No data-text markers: text overlap checks are limited; visually inspect the PNG');
  return {failures:[...new Set(failures)], warnings, width:r.width,height:r.height,text:root.innerText};
}"""


def dimensions(canvas):
    if not isinstance(canvas, dict):
        raise ValueError('canvas must contain width and height in pixels')
    result = []
    for name in ('width', 'height'):
        value = canvas.get(name)
        if isinstance(value, bool) or not isinstance(value, int) or not 64 <= value <= 8192:
            raise ValueError(f'{name} must be an integer from 64 to 8192')
        result.append(value)
    return tuple(result)


def safe_json(data):
    return json.dumps(data, ensure_ascii=False).replace('&', '\\u0026').replace('<', '\\u003c').replace('>', '\\u003e').replace('\u2028', '\\u2028').replace('\u2029', '\\u2029')


def load_manifest(path, template_path, limit):
    manifest = json.loads(path.read_text(encoding='utf-8'))
    width, height = dimensions(manifest.get('canvas'))
    posts = manifest.get('posts')
    if not isinstance(posts, list) or not posts:
        raise ValueError('posts must be a nonempty array')
    template = template_path.read_text(encoding='utf-8')
    if template.count(MARKER) != 1:
        raise ValueError(f'Template must contain exactly one {MARKER} marker inside its JSON data script')
    for marker, filename in (('__SOCIAL_SANS_FONT__', 'DMSans.ttf'), ('__SOCIAL_SERIF_FONT__', 'Fraunces.ttf')):
        if marker in template:
            encoded = base64.b64encode((ROOT/'templates'/'fonts'/filename).read_bytes()).decode('ascii')
            template = template.replace(marker, 'data:font/ttf;base64,'+encoded)
    ids, records = set(), []
    for i, post in enumerate(posts, 1):
        if not isinstance(post, dict):
            raise ValueError(f'Post {i} must be an object')
        identifier = str(post.get('id', f'{i:03d}'))
        if not re.fullmatch(r'[A-Za-z0-9][A-Za-z0-9_-]{0,79}', identifier):
            raise ValueError(f'Unsafe post id: {identifier!r}; use letters, digits, hyphens or underscores')
        if identifier in ids:
            raise ValueError(f'Duplicate post id: {identifier}')
        ids.add(identifier)
        theme = {**manifest.get('theme', {}), **post.get('theme', {})}
        theme['palette'] = {**manifest.get('theme', {}).get('palette', {}), **post.get('theme', {}).get('palette', {})}
        data = {**post, 'canvas': {'width': width, 'height': height}, 'theme': theme}
        records.append({'id':identifier, 'width':width, 'height':height, 'html':template.replace(MARKER, safe_json(data))})
    return manifest, records[:limit] if limit else records


def launch_browser(playwright, specified=None):
    candidates = []
    if specified:
        candidates.append({'executable_path': specified})
    elif os.environ.get('SOCIAL_CHROMIUM_PATH'):
        candidates.append({'executable_path': os.environ['SOCIAL_CHROMIUM_PATH']})
    else:
        candidates.append({})
        for name in ('chromium', 'chromium-browser', 'google-chrome', 'google-chrome-stable'):
            executable = shutil.which(name)
            if executable:
                candidates.append({'executable_path': executable})
    errors = []
    for options in candidates:
        try:
            return playwright.chromium.launch(headless=True, **options)
        except Exception as exc:
            errors.append(str(exc).splitlines()[0])
    raise RuntimeError('No usable Chromium. Run python -m playwright install chromium, or pass --browser PATH. ' + ' | '.join(errors))


def png_size(path):
    header = path.read_bytes()[:24]
    if header[:8] != b'\x89PNG\r\n\x1a\n':
        raise ValueError('Output is not a PNG')
    return struct.unpack('>II', header[16:24])


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    modes = parser.add_mutually_exclusive_group(required=True)
    modes.add_argument('--manifest', type=Path)
    modes.add_argument('--html', type=Path)
    parser.add_argument('--template', type=Path, default=ROOT/'templates'/'starter.html')
    parser.add_argument('--width', type=int)
    parser.add_argument('--height', type=int)
    parser.add_argument('--selector', default='#canvas')
    parser.add_argument('--output-dir', type=Path, required=True)
    parser.add_argument('--limit', type=int, help='Render the first N posts for a sample')
    parser.add_argument('--browser', help='Chromium executable path')
    parser.add_argument('--allow-network', action='store_true', help='Permit remote fonts/assets; prefer local embedded assets')
    parser.add_argument('--overwrite', action='store_true', help='Replace files in the selected output directory')
    args = parser.parse_args()
    if args.limit is not None and args.limit < 1:
        parser.error('--limit must be positive')
    output = args.output_dir.resolve()
    if output.exists() and any(output.iterdir()) and not args.overwrite:
        parser.error('Output directory is not empty. Choose a fresh directory or explicitly use --overwrite.')
    output.mkdir(parents=True, exist_ok=True)
    html_dir, png_dir = output/'html', output/'png'
    html_dir.mkdir(exist_ok=True); png_dir.mkdir(exist_ok=True)
    if args.manifest:
        source_manifest, records = load_manifest(args.manifest.resolve(), args.template.resolve(), args.limit)
        (output/'project.json').write_text(json.dumps(source_manifest,ensure_ascii=False,indent=2)+'\n', encoding='utf-8')
        (output/'template.html').write_text(args.template.read_text(encoding='utf-8'), encoding='utf-8')
        for record in records:
            record['source'] = html_dir/f"post-{record['id']}.html"
            record['source'].write_text(record.pop('html'), encoding='utf-8')
    else:
        width,height = dimensions({'width':args.width,'height':args.height})
        # Keep the original path during rendering so existing relative local assets work.
        records = [{'id':'001','width':width,'height':height,'source':args.html.resolve()}]
        shutil.copyfile(args.html.resolve(), html_dir/'post-001.html')
    try:
        from playwright.sync_api import sync_playwright
    except ImportError as exc:
        raise RuntimeError('Playwright is missing. Install in a task-local virtual environment: python -m pip install playwright') from exc
    report = {'renderer':'Playwright Chromium','device_scale_factor':1,'automated_checks_only':True,'images':[]}
    with sync_playwright() as playwright:
        browser = launch_browser(playwright, args.browser)
        try:
            for record in records:
                width,height = record['width'],record['height']
                page = browser.new_page(viewport={'width':width,'height':height},device_scale_factor=1)
                console_errors,blocked,asset_errors = [],[],[]
                page.on('pageerror', lambda error: console_errors.append(str(error)))
                page.on('requestfailed', lambda request: asset_errors.append(request.url))
                def route_request(route):
                    url = route.request.url
                    if not args.allow_network and url.startswith(('http://','https://')):
                        blocked.append(url); route.abort()
                    else:
                        route.continue_()
                page.route('**/*', route_request)
                item = {'id':record['id'],'requested_size':[width,height],'png':f"png/post-{record['id']}.png"}
                try:
                    page.goto(record['source'].as_uri(),wait_until='load',timeout=30000)
                    page.add_style_tag(content='*,*::before,*::after{animation:none!important;transition:none!important;caret-color:transparent!important}')
                    page.evaluate("async () => { await document.fonts.ready; await Promise.all(Array.from(document.images).map(i => i.decode().catch(() => {}))); await new Promise(r => requestAnimationFrame(() => requestAnimationFrame(r))); }")
                    root = page.locator(args.selector)
                    if root.count() != 1:
                        raise ValueError(f'Expected exactly one {args.selector} root, found {root.count()}')
                    item.update(page.evaluate(CHECK_JS, {'selector':args.selector,'width':width,'height':height}))
                    box=root.bounding_box()
                    if box is None or abs(box['x'])>0.1 or abs(box['y'])>0.1:
                        item['failures'].append('Canvas must start at viewport position 0,0; remove body margins')
                    target=output/item['png']
                    # Viewport screenshot, not full_page: preserve exact platform dimensions.
                    page.screenshot(path=str(target),full_page=False,animations='disabled')
                    item['actual_size']=list(png_size(target))
                    if item['actual_size'] != [width,height]:
                        item['failures'].append('PNG dimensions are incorrect')
                    if console_errors: item['failures'] += ['JavaScript: '+e for e in console_errors]
                    if blocked: item['failures'].append('Remote assets blocked; embed them locally or explicitly allow network')
                    elif asset_errors: item['failures'].append('An asset request failed')
                    item['status']='pass' if not item['failures'] else 'fail'
                except Exception as exc:
                    item.update(status='fail',failures=[str(exc)])
                finally:
                    page.close()
                report['images'].append(item)
                print(f"{record['id']}: {item['status']} ({width}x{height})",flush=True)
                for failure in item.get('failures',[]): print('  '+failure,flush=True)
        finally:
            browser.close()
    report['passed']=sum(i['status']=='pass' for i in report['images'])
    report['failed']=len(records)-report['passed']
    (output/'render-report.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
    with zipfile.ZipFile(output/'images.zip','w',zipfile.ZIP_DEFLATED) as archive:
        for item in report['images']:
            if item['status']=='pass': archive.write(output/item['png'],Path(item['png']).name)
    license_dir=output/'licenses'
    license_dir.mkdir(exist_ok=True)
    for notice in (ROOT/'templates'/'fonts').glob('*-OFL.txt'):
        shutil.copyfile(notice,license_dir/notice.name)
    if args.manifest:
        rerun = 'python scripts/render_images.py --manifest project.json --output-dir new-render'
    else:
        rerun = f'python scripts/render_images.py --html html/post-001.html --width {records[0]["width"]} --height {records[0]["height"]} --output-dir new-render'
    run_note = ('# Reuse this coded design\n\nOpen a generated file in html/ to inspect or edit the complete design. '
                'For data-driven reruns, edit project.json and templates/starter.html when present.\n\n'
                'Requires Python 3.10+ and Playwright/Chromium. In a local virtual environment run:\n\n'
                '```bash\npython -m pip install playwright\npython -m playwright install chromium\n'+rerun+'\n```\n\n'
                'Use a fresh output directory. Inspect the PNGs and render report before delivery. '
                'Additional custom assets must be embedded or bundled with working relative paths; '
                'this exporter does not discover arbitrary external assets. Keep font and asset license notices.\n')
    (output/'RUN.md').write_text(run_note,encoding='utf-8')
    with zipfile.ZipFile(output/'sources.zip','w',zipfile.ZIP_DEFLATED) as archive:
        for source in list(html_dir.glob('*.html'))+list(license_dir.glob('*.txt')):
            archive.write(source,source.relative_to(output))
        for filename in ('project.json','template.html','RUN.md'):
            source=output/filename
            if source.exists(): archive.write(source,filename)
        archive.write(Path(__file__).resolve(),'scripts/render_images.py')
        for font in (ROOT/'templates'/'fonts').iterdir():
            if font.is_file(): archive.write(font,Path('templates/fonts')/font.name)
        if (output/'template.html').exists():
            archive.write(output/'template.html','templates/starter.html')
    print(f"Rendered {len(records)}: {report['passed']} passed, {report['failed']} failed. Visually inspect before delivery.",flush=True)
    return 2 if report['failed'] else 0


if __name__ == '__main__':
    try:
        raise SystemExit(main())
    except (ValueError, RuntimeError, OSError, json.JSONDecodeError) as exc:
        print(f'Error: {exc}',file=sys.stderr)
        raise SystemExit(1)
