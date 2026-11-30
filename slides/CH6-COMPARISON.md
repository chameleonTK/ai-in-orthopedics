# Chapter 6 comparison deck

Historical record: the comparison source, slide fragments and finalizer described below were removed during consolidation. Edit and compile `main.tex` for the current deck. `main-ch6.pdf`, baseline PDF snapshots, image assets and validation records are retained. The commands below describe the former comparison workflow.

Entry point: `main-ch6.tex`. Output: `main-ch6.pdf`.

The 22 supplied DEVELOP designs replace original PDF pages 65–75 and occupy pages 65–86 in the comparison deck. The complete deck has 95 pages. Original pages 1–64 precede the replacement; original pages 76–84 follow as pages 87–95. The original DEVELOP divider and tools gallery on pages 63–64 remain, so the supplied new checkpoint is intentionally repeated at page 65.

Each new slide is editable in `assets/figures/develop-ch6/slide-01.tex` through `slide-22.tex`. They reuse the existing palette, fonts, navigation, cards and takeaway/source components. Presenter scripts are embedded in `\note{...}` commands. Sources remain clickable.

The existing `main.tex` and `main.pdf` were already out of sync before this task: the source omitted original PDF page 45, and pages 28, 44 and 46 rendered differently. To preserve the requested PDF baseline without changing either original file, those four retained pages are vector PDF snapshots in the comparison copy, with their source links restored. Their original editable material remains available in the original project. All 22 new slides remain editable LaTeX. The finalizer restores those four native PDF pages and their clickable source annotations after compilation; this also avoids tiny rounding differences from embedding PDF pages in LaTeX.

Compile from this directory with XeLaTeX, then finalize with `qpdf` installed:

```sh
latexmk -xelatex -halt-on-error -interaction=nonstopmode -outdir=build/slides main-ch6.tex
python3 finalize-ch6.py
```

The wrist images are cropped from the cited paper's Figure 1 under CC BY 4.0 and explicitly labeled as manual reference annotations. Other new illustrations are editable teaching schematics. See `assets/figures/develop-ch6/IMAGE-SOURCES.md` for image provenance.

Validation records are in `build-ch6/VALIDATION.md`, `build-ch6/build-check.txt` and `build-ch6/preservation-result.json`.
