Historical record: the comparison source and generation scripts described below were removed during consolidation. Use `../main.tex` for the current deck; `../main-ch7.pdf` and review records remain available.

# Responsible AI comparison deck

Final source: `../main-ch7.tex`.
Final PDF: `../main-ch7.pdf`.

All20 supplied designs are included. The current editable83-frame baseline yields96 pages; new designs occupy76–95. The saved original84-page PDF was one page behind the source because of an earlier AUTOMATE merge. The original files remain intact.

From the `slides/` directory:

```sh
python3 build-ch7/assemble.py
latexmk -xelatex -halt-on-error -interaction=nonstopmode -outdir=build-ch7/latex main-ch7.tex
cp build-ch7/latex/main-ch7.pdf main-ch7.pdf
python3 build-ch7/check_preservation.py
```

Edit individual complete frames in `assets/figures/responsible-ch7/slide-NN.tex`, then assemble. Existing fonts, palettes, footers, research components and the staircase design are reused. Speaker scripts are embedded in notes. The official NRCT cover and QR are local assets; source provenance is recorded in `official-source-checks.md`.

The parent applies the original triangle title decoration at a fixed page position only within the new section. The original source prefix and final takeaway are preserved verbatim.
