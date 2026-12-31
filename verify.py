"""Verify the catalog and optionally the downloaded release assets."""
import hashlib
import json
import re
import sys
import zipfile
from pathlib import Path

root = Path(__file__).resolve().parent
release = Path(sys.argv[1]) if len(sys.argv) > 1 else None
active = json.loads((root / 'registry.json').read_text())
reviews = json.loads((root / 'review.json').read_text())
assert len(active['shells']) == active['count']
assert len({r['slug'] for r in reviews}) == len(reviews)
assert {r['slug'] for r in reviews if r['source'] == 'download'} == {r['slug'] for r in active['shells']}
included = active['included']
assert {r['slug'] for r in included} == {r['slug'] for r in reviews if r['source'] == 'built-in'}
assert all('downloadUrl' not in r and 'zipFile' not in r for r in included)
rows = active['shells'] + included
assert len({r['id'] for r in rows}) == len({r['slug'] for r in rows}) == len(rows)
assert all(not r.get('localOnly') for r in rows)
by_slug = {row['slug']: row for row in rows}
for slug, style in [('brio_lantern_ink', 'Lantern Ink'), ('brio_24fps', 'Classic')]:
    row = by_slug[slug]
    assert (row['family'], row['variation']) == ('Brio', style) and row['starter'], slug
for base, family, edition in [('orbi_navy', 'Orbi Navy', 'Blue Hour'), ('orbi_pink', 'Orbi Pink', 'Sugar Orbit')]:
    for slug, style in [(base, 'Classic'), (base + '_3x', edition)]:
        row = by_slug[slug]
        assert (row['family'], row['variation']) == (family, style), slug
assert all(r['id'] == r['slug'] + '_shimeji' for r in active['shells'])
starters = sorted(r['starterOrder'] for r in rows if r.get('starter'))
assert starters == list(range(1, len(starters)+1))
assert {r['slug'] for r in reviews if r['starter']} == {r['slug'] for r in rows if r.get('starter')}
pairs = [line.split() for line in (root / 'SHA256SUMS').read_text().splitlines()]
sums = {path: sha for sha, path in pairs}
assert len(sums) == len(pairs), 'Duplicate paths in SHA256SUMS'
review_by_slug = {row['slug']: row for row in reviews}
for row in rows:
    assert bool(row.get('starter')) == ('starterOrder' in row), row['slug']
    if row.get('status'):
        assert row['status'] == review_by_slug[row['slug']]['status'], row['slug']

for row in active['shells']:
    assert sums[row['zipFile']] == row['sha256']
    if row.get('previewRef'):
        assert re.fullmatch('[0-9a-f]{40}', row['previewRef']), row['slug']
        assert (root / 'previews' / (row['slug'] + '.png')).is_file()
    if 'previewActions' in row:
        actions = row['previewActions']
        assert row.get('previewRef') and isinstance(actions, list) and len(actions) <= 6, row['slug']
        assert len(set(actions)) == len(actions), row['slug']
        for action in actions:
            assert re.fullmatch('[a-z0-9][a-z0-9_-]{0,79}', action), action
            assert 'actions' not in row or action in row['actions'], action
            sample = root / 'previews' / row['slug'] / (action + '.gif')
            with sample.open('rb') as stream:
                assert stream.read(6) in (b'GIF87a', b'GIF89a'), sample
print(f'Checked {len(rows)} public shells and {len(starters)} starters.')
if sys.argv[1:] == ['--registry-only']:
    sys.exit(0)
retired = json.loads((root / 'archive/registry.json').read_text())
assert len(retired['shells']) == retired['count']
seen = set()
checked = 0
for item in active['shells'] + retired['shells']:
    slug = item['slug']
    assert slug not in seen and slug.replace('_', '').isalnum(), slug
    seen.add(slug)
    assert item['zipFile'] == 'zips/' + slug + '.zip'
    assert item['downloadUrl'].endswith('/' + slug + '.zip')
    path = root / item['zipFile']
    if '/releases/download/' in item['downloadUrl']:
        if release is None:
            continue
        path = release / path.name
    assert path.stat().st_size == item['sizeBytes'], slug
    sha = hashlib.sha256()
    with path.open('rb') as f:
        for block in iter(lambda: f.read(1 << 20), b''):
            sha.update(block)
    assert sha.hexdigest() == item['sha256'], slug
    with zipfile.ZipFile(path) as z:
        assert z.testzip() is None, slug
        assert json.loads(z.read('manifest.json'))['slug'] == slug
        if item in active['shells']:
            assert {'idle.gif', 'walk.gif', 'run.gif'} <= set(z.namelist()), slug
    checked += 1
print(f'Checked {checked} of {len(seen)} ZIPs including the archive.')
if not release:
    print('Pass the directory of downloaded release assets to include release assets.')
