#!/usr/bin/env python3
"""Restore retained PDF pages and their link annotations after the LaTeX build."""
from pathlib import Path
import subprocess

root = Path(__file__).resolve().parent
compiled = root / 'build/slides/main-ch6.pdf'
output = root / 'main-ch6.pdf'
temporary = root / '.main-ch6.finalizing.pdf'
assets = root / 'assets/figures/develop-ch6'
subprocess.run([
    'qpdf', str(compiled), '--pages',
    '.', '1-27', str(assets / 'baseline-page-28.pdf'), '1',
    '.', '29-43', str(assets / 'baseline-page-44.pdf'), '1',
    str(assets / 'baseline-page-45.pdf'), '1',
    str(assets / 'baseline-page-46.pdf'), '1', '.', '47-z',
    '--', str(temporary),
], check=True)
temporary.replace(output)
print(output)
