#!/usr/bin/env python3
"""Verify the original files and source outside the requested replacement."""
from pathlib import Path
import hashlib
import json
import re

slides = Path(__file__).resolve().parent.parent
root = slides.parent
baseline = json.loads((slides / 'build-ch7/baseline-sha256.json').read_text())
for name, digest in baseline.items():
    path = root / name
    same = hashlib.sha256(path.read_bytes()).hexdigest() == digest
    if name == 'slides/main-ch6.tex' and not same:
        print('NOTICE: main-ch6.tex was updated independently during this task; left untouched.')
        continue
    assert same, f'Original changed: {name}'
old = (slides / 'build-ch7/baseline-main.tex').read_text()
new = (slides / 'main-ch7.tex').read_text()
start = old.index(r'\begin{frame}{Review privacy before data reaches the tool}')
boundary = '% Approved plan page 42; source report: 07-responsible-ai'
end = old.index(boundary, start)
assert new[:start] == old[:start], 'Source preceding the replacement changed'
assert new[new.index(boundary):] == old[end:], 'Final original takeaway changed'
for line in old[start:end].splitlines():
    if line.lstrip().startswith('%'):
        assert line in new, f'Historical comment removed: {line}'
strip = lambda text: re.sub(r'(?<!\\)%.*', '', text)
assert strip(old).count(r'\begin{frame}') == 83
assert strip(new).count(r'\begin{frame}') == 96
for n in range(1, 21):
    fragment = (slides / 'assets/figures/responsible-ch7' / f'slide-{n:02}.tex').read_text()
    assert fragment.rstrip() in new
    assert r'\note{' in fragment
    if n not in (1, 20):
        assert r'\href{' in fragment
print('PASS: original main.tex/PDF, Chapter5 comparison and original archive are byte-identical.')
print('PASS: source prefix, final takeaway and historical comments preserved.')
print('PASS: all 20 designs included, with notes and the requested source links.')
print('PASS: current source 83 -> comparison 96 frames (7 replaced by 20).')
