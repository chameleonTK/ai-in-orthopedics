#!/usr/bin/env python3
"""Assemble the Level5 comparison deck while preserving existing presentations."""
from pathlib import Path

slides = Path(__file__).resolve().parent.parent
original = (slides / 'main.tex').read_text()
start = original.index(r'\begin{frame}{A prototype makes assumptions testable}')
boundary = r'\slsetlevel{6}\section{06 / DEVELOP}'
end = original.index(boundary, start)
comments = '\n'.join(line for line in original[start:end].splitlines() if line.lstrip().startswith('%'))
parts = []
for number in range(1, 18):
    path = slides / 'assets/figures/prototype-ch5' / f'slide-{number:02}.tex'
    parts.append(f'% PROTOTYPE revision slide {number:02}; replacement begins at original PDF page54.\n' + path.read_text().rstrip())
replacement = '% Historical comments retained from the replaced original frames.\n' + comments + '\n\n'
replacement += '\n\n'.join(parts) + '\n\n'
result = original[:start] + replacement + original[end:]
(slides / 'main-ch5.tex').write_text(result)
assert result[:start] == original[:start]
assert result[result.index(boundary):] == original[end:]
print('Assembled main-ch5.tex: original54-60 replaced by17slides; original52-53 retained; expected92pages.')
