#!/usr/bin/env python3
"""Refresh only the yeony.app artwork from one successful Pages deployment."""
import argparse
from hashlib import sha256
from html.parser import HTMLParser
import json
from pathlib import Path
import re
from urllib.parse import urlsplit
from urllib.request import Request, urlopen
from xml.etree import ElementTree as ET

if __package__:
    from . import portfolio, suite
else:
    import portfolio
    import suite

REPO = 'Velbitty/Creative-Suite'
MAX_BYTES = 2 * 1024 * 1024


def download(url):
    request = Request(url, headers={'User-Agent': 'Velbitty-profile-sync'})
    with urlopen(request, timeout=20) as response:
        body = response.read(MAX_BYTES + 1)
    if not 0 < len(body) <= MAX_BYTES:
        raise ValueError('Unexpected response size for ' + url)
    return body


def deployment():
    api = f'https://api.github.com/repos/{REPO}/actions/runs'
    result = json.loads(download(api + '?event=dynamic&status=success&per_page=10'))
    for run in result['workflow_runs']:
        if (run['name'] == 'pages build and deployment' and run['conclusion'] == 'success'
                and run['head_branch'] in ('main', 'gh-pages')
                and re.fullmatch('[a-f0-9]{40}', run['head_sha'])):
            return run['head_sha']
    raise ValueError('No successful Creative-Suite Pages deployment found')


class Header(HTMLParser):
    brand = False
    logo = None

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if tag == 'a':
            self.brand = 'brand' in attrs.get('class', '').split()
        elif self.brand and tag == 'img':
            self.logo = attrs['src']

    def handle_endtag(self, tag):
        if tag == 'a':
            self.brand = False


def relative(src):
    url = urlsplit(src)
    path = url.path.removeprefix('./').removeprefix('/')
    if url.scheme or url.netloc or not re.fullmatch(r'[\w-][\w./-]*', path) or '..' in path:
        raise ValueError('Expected an image path inside Creative-Suite')
    return path


def sources(html):
    # Read the paths as data. Never import or execute the upstream JavaScript.
    header = Header()
    header.feed(html)
    picker = re.search(
        r"""const\s+logoPath\s*=[^;]*?===?\s*['"]pro['"]\s*\?\s*['"]([^'"]+)['"]\s*:\s*['"]([^'"]+)['"]""",
        html)
    if not header.logo or not picker:
        raise ValueError('Check the header and icon picker in the deployed index.html')
    yield 'logo', relative(header.logo)
    pro, reference = map(relative, picker.groups())
    for slug in suite.SLUGS:
        yield slug, slug + '/' + pro
        yield slug + '-reference', slug + '/' + reference


def image_type(raw):
    if (raw.startswith(b'\x89PNG\r\n\x1a\n') and raw[12:16] == b'IHDR'
            and raw.endswith(b'IEND\xaeB\x60\x82')):
        return 'png'
    if (raw[:4] == b'RIFF' and raw[8:12] == b'WEBP' and raw[12:16] in (b'VP8 ', b'VP8L', b'VP8X')
            and int.from_bytes(raw[4:8], 'little') + 8 == len(raw)):
        return 'webp'
    if raw.startswith(b'\xff\xd8\xff') and raw.endswith(b'\xff\xd9'):
        return 'jpg'
    if raw.lstrip().startswith((b'<svg', b'<?xml')) and b'<!' not in raw:
        root = ET.fromstring(raw)
        if root.tag == '{http://www.w3.org/2000/svg}svg' and not re.search(
                rb'<(?:\w+:)?(?:script|foreignObject)\b|\son\w+\s*=|(?:href|src)\s*=\s*["\x27](?!#)',
                raw, re.I):
            return 'svg'
    raise ValueError('Unsupported or incomplete suite artwork')


def sync(read):
    # Check every file before replacing even one of the last known good images.
    originals = {}
    for key, path in sources(read('index.html').decode('utf-8')):
        raw = read(path)
        extension = image_type(raw)
        stem = 'yeony-' + sha256(raw).hexdigest()[:8] if key == 'logo' else key
        originals[key] = (suite.ASSETS / f'{stem}.{extension}', raw)
    for key, (path, raw) in originals.items():
        previous = suite.asset(key)
        if previous != path or previous.read_bytes() != raw:
            print('Updating', key)
            path.write_bytes(raw)
            if previous != path:
                previous.unlink()

    suite.build(portfolio.OUT / 'suite', portfolio.SUITE_NAMES)
    names = ('banner', 'banner-mobile', *suite.SLUGS)
    urls = {slug: portfolio.suite_src(slug) for slug in names}
    # Leave prose, links and the other profile sections untouched.
    for lang in portfolio.LANGS:
        doc = portfolio.ROOT / ('README.md' if lang == 'ko' else f'README.{lang}.md')
        text = doc.read_text()
        for slug, url in urls.items():
            base = re.escape(url.split('?')[0])
            text, count = re.subn(base + r'\?v=[a-f0-9]+', url, text)
            if count != 1:
                raise ValueError(f'{doc.name} must contain one link for {slug}')
        if text != doc.read_text():
            doc.write_text(text)
    print('Verified the logo, both sets of six icons and all six profile translations.')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--from-dir', type=Path, help='use a local Creative-Suite snapshot')
    args = parser.parse_args()
    if args.from_dir:
        sync(lambda path: (args.from_dir / path).read_bytes())
    else:
        revision = deployment()
        print(f'Using https://github.com/{REPO}/commit/{revision}', flush=True)
        sync(lambda path: download(f'https://raw.githubusercontent.com/{REPO}/{revision}/{path}'))
