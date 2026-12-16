"""Validate the built static portfolio without any external dependencies."""
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlsplit

root = Path(__file__).resolve().parent / 'dist'
class Page(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.internal = set()
        self.h1 = 0
    def handle_starttag(self, tag, attrs):
        self.h1 += tag == 'h1'
        self.internal.update(urlsplit(v).path for k, v in attrs if k in ('href', 'src') and v and v.startswith('/') and not v.startswith('//'))

html = list(root.rglob('*.html'))
assert len(html) >= 15, f'Unexpected number of HTML files: {len(html)}'
for route in ('about','works','articles','collection','service','contact','sponsor','visitors','works/nivasa','works/atomicbridge'):
    assert (root/route/'index.html').is_file(), f'Missing route: {route}'
for file in html:
    page = Page()
    page.feed(file.read_text(encoding='utf-8'))
    assert page.h1 == 1, f'Expected one main heading: {file}'
    for asset in ('/assets/motion.css', '/assets/motion.js'):
        assert asset in page.internal, f'Missing {asset} in {file}'
    for ref in page.internal:
        local = root / ref.lstrip('/')
        assert local.is_file() or (local / 'index.html').is_file(), f'Broken internal link {ref}: {file}'
print(f'{len(html)} pages and all internal links verified.')
