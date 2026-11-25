# Practical AI for Orthopedic Surgeons

Current deck: **87 pages**. The 25 November continuation inserts RESEARCH pages 37–45 after page 36, preserving all prior slides. AUTOMATE starts on page 46. Review notes and checks: `build/research-pages-37-45/`.

Compile `main.tex` with **XeLaTeX**. The bundled `assets/fonts/` directory must travel with the source.

```sh
latexmk -xelatex -halt-on-error -interaction=nonstopmode main.tex
```

For Overleaf, upload the contents of the source archive, set the main document to `main.tex`, and select XeLaTeX.

The presentation follows `../presentation.md` and the visual components in `../slide-guideline-latex/main.tex`. Seven checkpoint title pages introduce ASK, INTEGRATE, RESEARCH, AUTOMATE, PROTOTYPE, DEVELOP, and Responsible AI. The footer identifies the active checkpoint within each level; introductory pages 2–6 have no active checkpoint. Responsible AI applies across the entire journey.

Speaker scripts are embedded in `\note{...}` commands. To render them, replace `\setbeameroption{hide notes}` with `\setbeameroption{show notes}` and compile a separate copy.

The seven local research reports supply the evidence. Per-slide source links point to the cited original studies or official documents. Synthetic examples illustrate workflows and tests.

`outline.md` records the slide sequence and source coverage; `VALIDATION.md` records the final build and visual review. `coverage-verification.md` maps the revised presentation to all 42 pages of the original plan and the Word guideline's topic groups. `coverage-audit.md` preserves the audit of the earlier 50-slide version. `siriraj-source.md` records the primary-source scope of the added non-orthopedic comparison.

Page 6 embeds official tool identity assets. Each of the six functional levels also has a dedicated tools page immediately after its checkpoint divider. Their sources and the few text-only project names are documented in `assets/logos/README.md` and `assets/logos/sources.json`.

The 15 November ASK revision now has four teaching slides on pages 9–12: six practical use cases, separate research findings, an annotated seven-component prompt, and a six-stage prompt chain with two human review gates. The deck has 78 pages. The tools galleries are on pages 8 (ASK), 14 (INTEGRATE), 20 (RESEARCH), 38 (AUTOMATE), 49 (PROTOTYPE) and 58 (DEVELOP). SKELEX and MedSigLIP also appear in the overview on page 6 and the provenance table on page 66. The source mapping and page changes are recorded in `outline.md` and `coverage-verification.md`.


The 25 November research revision replaces pages 21–36 with the approved six-stage introduction, tool comparisons, QUESTION, SEARCH and STUDY-LEVEL EVIDENCE teaching pages. Editable fragments and shared components are in `assets/figures/research/`. The deck remains 78 pages; the other pages retain their existing order. Public interface provenance is in `assets/figures/research/IMAGE-SOURCES.md`; review and preservation evidence are in `build/research-pages-21-36/`.
