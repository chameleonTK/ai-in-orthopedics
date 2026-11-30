#!/usr/bin/env python3
"""Compare untouched files and rendered original page bodies."""
from pathlib import Path
import hashlib
import json
from PIL import Image, ImageChops

slides = Path(__file__).resolve().parent.parent
workspace = slides.parent
build = slides / 'build-ch5'
hashes = json.loads((build / 'original-file-hashes.json').read_text())
changed = [name for name, expected in hashes.items()
           if hashlib.sha256((workspace / name).read_bytes()).hexdigest() != expected]
assert not changed, f'Existing files changed: {changed}'
original = (slides / 'main.tex').read_text()
revised = (slides / 'main-ch5.tex').read_text()
start = original.index(r'\begin{frame}{A prototype makes assumptions testable}')
suffix = r'\slsetlevel{6}\section{06 / DEVELOP}'
assert original[:start] == revised[:start]
assert original[original.index(suffix):] == revised[revised.index(suffix):]
failures = []
pairs = [(n, n) for n in range(1, 54)] + [(n, n + 10) for n in range(61, 83)]
for old, new in pairs:
    old_image = Image.open(build / 'baseline' / f'page-{old:02}.png').convert('RGB')
    new_image = Image.open(build / 'comparison' / f'page-{new:02}.png').convert('RGB')
    assert old_image.size == new_image.size
    height = old_image.height if old <= 53 else old_image.height - round(9 * 60 / 25.4)
    bounds = (0, 0, old_image.width, height)
    box = ImageChops.difference(old_image.crop(bounds), new_image.crop(bounds)).getbbox()
    if box:
        failures.append({'old': old, 'new': new, 'difference_bounds': box})
result = {'existing_files_unchanged': len(hashes), 'unaffected_pages_compared': len(pairs),
          'new_slide_pages': [54, 70], 'expected_total_pages': 92, 'visual_differences': failures}
(build / 'preservation-result.json').write_text(json.dumps(result, indent=2))
print(json.dumps(result, indent=2))
assert not failures, 'Unreplaced page bodies differ'
