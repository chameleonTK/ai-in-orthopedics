# Practical AI for Orthopedic Surgeons

Compile `main.tex` with **XeLaTeX**. The bundled `assets/fonts/` directory must travel with the source.

```sh
latexmk -xelatex -halt-on-error -interaction=nonstopmode main.tex
```

For Overleaf, upload the contents of the source archive, set the main document to `main.tex`, and select XeLaTeX.

The presentation follows `../presentation.md` and the visual components in `../slide-guideline-latex/main.tex`. Seven checkpoint title pages introduce ASK, INTEGRATE, RESEARCH, AUTOMATE, PROTOTYPE, DEVELOP, and Responsible AI. The footer identifies the active checkpoint on content slides. Responsible AI applies across the entire journey.

Speaker scripts are embedded in `\note{...}` commands. To render them, replace `\setbeameroption{hide notes}` with `\setbeameroption{show notes}` and compile a separate copy.

The seven local research reports supply the evidence. Per-slide source links point to the cited original studies or official documents. Synthetic examples illustrate workflows and tests.

`outline.md` records the slide sequence and source coverage; `VALIDATION.md` records the final build and visual review. `coverage-verification.md` maps the revised presentation to all 42 pages of the original plan and the Word guideline's topic groups. `coverage-audit.md` preserves the audit of the earlier 50-slide version. `siriraj-source.md` records the primary-source scope of the added non-orthopedic comparison.
