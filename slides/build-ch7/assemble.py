#!/usr/bin/env python3
"""Build a comparison source without changing the original presentation."""
from pathlib import Path
import re

slides = Path(__file__).resolve().parent.parent
original = (slides / 'build-ch7/baseline-main.tex').read_text()
start = original.index(r'\begin{frame}{Review privacy before data reaches the tool}')
end = original.index('% Approved plan page 42; source report: 07-responsible-ai', start)
comments = '\n'.join(line for line in original[start:end].splitlines() if line.lstrip().startswith('%'))
parts = []
for n in range(1, 21):
    path = slides / 'assets/figures/responsible-ch7' / f'slide-{n:02}.tex'
    parts.append(f'% Responsible AI supplied design {n:02}; inserted at original PDF page 77.\n' + path.read_text().rstrip())
title_template = r'''\begingroup
% The original title decoration is anchored to the page for consistent placement.
\setbeamertemplate{frametitle}{%
  \vspace{5mm}%
  \begin{tikzpicture}[remember picture,overlay,shift={(current page.south west)},x=1mm,y=1mm]
    \fill[slprimary] (4,77)--(4,82)--(8.2,79.5)--cycle;
  \end{tikzpicture}%
  \insertframetitle\par\vspace{1mm}}
'''
replacement = '% Historical comments retained from replaced frames.\n' + comments + '\n\n' + title_template + '\n\n'.join(parts) + '\n' + r'\endgroup' + '\n\n'
result = original[:start] + replacement + original[end:]
assert result[:start] == original[:start]
assert result[result.index('% Approved plan page 42; source report: 07-responsible-ai'):] == original[end:]
(slides / 'main-ch7.tex').write_text(result)
print('Assembled main-ch7.tex: original 77-83 replaced by 20 designs; expected 96 pages. Current source prefix and final takeaway retained. Baseline PDF was stale by one page.')
