from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlsplit, unquote
import json

ROOT = Path(__file__).resolve().parents[1]
class Page(HTMLParser):
    def __init__(self):
        super().__init__()
        self.ids = set()
        self.links = []
    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if 'id' in a:
            assert a['id'] not in self.ids, f"Duplicate ID: {a['id']}"
            self.ids.add(a['id'])
        for key in ('src', 'href'):
            if key in a:
                self.links.append((tag, key, a[key]))

for name in ('index.html', 'en.html'):
    page = Page()
    page.feed((ROOT / name).read_text(encoding='utf-8'))
    for tag, key, value in page.links:
        url = urlsplit(value)
        if url.scheme or url.netloc:
            assert key != 'src' and tag != 'link', f"External resource: {value}"
            continue
        target = ROOT / unquote(url.path or name)
        assert target.resolve().is_relative_to(ROOT), value
        assert target.is_file(), f"Missing file: {value}"
        if not url.path and url.fragment:
            assert url.fragment in page.ids, f"Missing anchor: {value}"
    print(f"PASS {name}: {len(page.links)} references")
for name in ('local_music_moon.png', 'player-wide.png', 'listening-synced.png'):
    assert (ROOT / 'assets' / name).read_bytes().startswith(b'\x89PNG\r\n\x1a\n'), name
for name in ('01-the-evolution.mp3', '04-expansion.mp3', 'white-rosehip-beta-2026.mp3'):
    assert (ROOT / 'assets' / 'music' / name).stat().st_size > 1024, name
config = json.loads((ROOT / 'vercel.json').read_text())
assert 'raw.githubusercontent.com' not in json.dumps(config)
print('PASS local images, audio presence, CSP')
