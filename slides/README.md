# Practical AI for Orthopedic Surgeons

Current deck: **112 pages**. RESEARCH content occupies pages 21–40; AUTOMATE starts on page 41. Four additional research slides remain commented out with their source files preserved. Current cleanup and comparison results are recorded at the top of `VALIDATION.md`.

`main.tex` is the main source, including the current AUTOMATE slides inline. The older `main-ch4.tex` and duplicate AUTOMATE fragments have been removed; see [DEDUPLICATION.md](DEDUPLICATION.md) for the full deletion list. The separate `main-ch5.tex`, `main-ch6.tex` and `main-ch7.tex` comparison decks and their supporting files are retained unchanged.

Compile `main.tex` with **XeLaTeX**. The bundled `assets/fonts/` directory must travel with the source.

```sh
latexmk -xelatex -halt-on-error -interaction=nonstopmode -outdir=build/slides main.tex
cp build/slides/main.pdf main.pdf
```

For Overleaf, upload the contents of the source archive, set the main document to `main.tex`, and select XeLaTeX.

The presentation follows `../presentation.md` and the visual components in `../slide-guideline-latex/main.tex`. Seven checkpoint title pages introduce ASK, INTEGRATE, RESEARCH, AUTOMATE, PROTOTYPE, DEVELOP, and Responsible AI. The footer identifies the active checkpoint within each level; introductory pages 2–6 have no active checkpoint. Responsible AI applies across the entire journey.

Speaker scripts are embedded in `\note{...}` commands. To render them, replace `\setbeameroption{hide notes}` with `\setbeameroption{show notes}` and compile a separate copy.

The seven local research reports supply the evidence. Per-slide source links point to the cited original studies or official documents. Synthetic examples illustrate workflows and tests.

`outline.md` records the slide sequence and source coverage; `VALIDATION.md` records the final build and visual review. `coverage-verification.md` maps the revised presentation to all 42 pages of the original plan and the Word guideline's topic groups. These documents include historical revisions and page numbers; use the current page map below and `main.tex` for the active sequence. `coverage-audit.md` preserves the audit of the earlier 50-slide version. `siriraj-source.md` records the sources for the Siriraj One and Siriraj AIR introduction on page 92.

Page 6 embeds official tool identity assets. Each of the six functional levels also has a dedicated tools page immediately after its checkpoint divider. Their sources and the few text-only project names are documented in `assets/logos/README.md` and `assets/logos/sources.json`.

The four ASK teaching slides on pages 9–12 cover six practical use cases, separate research findings, an annotated seven-component prompt, and a six-stage prompt chain with two human review gates. The tools galleries are on pages 8 (ASK), 14 (INTEGRATE), 20 (RESEARCH), 42 (AUTOMATE), 52 (PROTOTYPE) and 70 (DEVELOP). SKELEX and MedSigLIP also appear in the overview on page 6 and the medical foundation model overview on page 87. The source mapping and historical page changes are recorded in `outline.md` and `coverage-verification.md`.


Editable research fragments and shared components are in `assets/figures/research/`. Public interface provenance is in `assets/figures/research/IMAGE-SOURCES.md`.


## Integrated PROTOTYPE and DEVELOP revisions — 30 November 2026

All replacement ranges refer to the PDFs present before this integration.

| Requested source | Replaced original main pages | New main pages |
|---|---|---|
| `main-ch5.pdf`, pages 55–70 | 53–59 | 53–68 |
| `main-ch6.pdf`, pages 66–86 | 62–72 | 71–91 |
| New Siriraj One / Siriraj AIR introduction | Additional slide | 92 |

The original DEVELOP divider and tools gallery move to pages 69–70; RESPONSIBLE AI occupies pages 93–112 after the Chapter 7 integration below. The existing PROTOTYPE divider and tools gallery stay on pages 51–52. Chapter 5 content is inline in `main.tex`; chapter 6 reuses `assets/figures/develop-ch6/slide-02.tex` through `slide-22.tex`. The new slide is `assets/figures/siriraj-medical-ai.tex`.

## Integrated RESPONSIBLE AI revision — 30 November 2026

`main-ch7.pdf` pages 77–94 (18 slides, supplied designs 02–19) replace the previous main PDF pages 94–100. They occupy final pages **94–111**. The existing RESPONSIBLE AI divider stays at page 93, and the original Key Takeaways moves from page 101 to page 112. The Siriraj introduction stays at page 92. The selected chapter 7 source and its local title template are copied inline into `main.tex`; the comparison deck is unchanged.

## Current research filenames

Active fragments use their PDF page number. Pages 21–36 and 39 use `page-NN.tex`; page 35 retains its existing filename. The remaining active files are `page-37-manuscript.tex`, `page-38-ai-review.tex`, and `page-40-disclosure.tex`. Their suffixes avoid collisions with preserved commented-out slides.

| Previous filename | Current filename |
|---|---|
| `page-28.tex` | `page-27.tex` |
| `page-29.tex` | `page-28.tex` |
| `page-30.tex` | `page-29.tex` |
| `page-31.tex` | `page-30.tex` |
| `researchrabbit-connectedpapers-comparison.tex` | `page-31.tex` |
| `page-33.tex` | `page-32.tex` |
| `page-34.tex` | `page-33.tex` |
| `page-36.tex` | `page-34.tex` |
| `page-39.tex` | `page-36.tex` |
| `page-41.tex` | `page-37-manuscript.tex` |
| `page-42.tex` | `page-38-ai-review.tex` |
| `page-43.tex` | `page-39.tex` |
| `page-44.tex` | `page-40-disclosure.tex` |

The commented-out inputs keep their original `page-37.tex`, `page-38.tex`, `page-40.tex`, and `page-45.tex` files. Shared components and other descriptive filenames are unchanged.

Historical build snapshots, previews, one-off generation/revision scripts, and disposable LaTeX outputs were removed. Older review records may refer to those removed build paths. Future build outputs are ignored by Git; the source archive includes the retained source, assets, fonts, licenses, and documentation.
