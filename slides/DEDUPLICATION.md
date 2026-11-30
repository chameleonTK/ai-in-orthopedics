# Slide source cleanup

`slides/main.tex` remains the main document. Its current AUTOMATE definitions, comments, slide order, and formatting are unchanged. The older AUTOMATE comparison sources and their obsolete assembly/check scripts were removed. Historical review records and PDFs remain available.

`main-ch5.tex`, its PDF, and all PROTOTYPE comparison assets and build files are unchanged, as requested. Their consolidation is deferred.

## Deleted files

- `slides/main-ch4.tex`
- `slides/assets/figures/automate-ch4/slide-01.tex`
- `slides/assets/figures/automate-ch4/slide-02.tex`
- `slides/assets/figures/automate-ch4/slide-03.tex`
- `slides/assets/figures/automate-ch4/slide-04.tex`
- `slides/assets/figures/automate-ch4/slide-05.tex`
- `slides/assets/figures/automate-ch4/slide-06.tex`
- `slides/assets/figures/automate-ch4/slide-07.tex`
- `slides/assets/figures/automate-ch4/slide-08.tex`
- `slides/assets/figures/automate-ch4/slide-09.tex`
- `slides/assets/figures/automate-ch4/slide-10.tex`
- `slides/assets/figures/automate-ch4/slide-11.tex`
- `slides/assets/figures/automate-ch4/slide-12.tex`
- `slides/build-ch4/assemble.py`
- `slides/build-ch4/check_preservation.py`
- `slides/build-ch4/preview/preview.tex`
- `slides/build-ch4/validation/main-ch4.tex`

## Verification

XeLaTeX rebuild passed (84 pages). All 84 pages render identically to the pre-cleanup build at 36 dpi. Extracted text, 151 URL targets, annotation rectangles, and page dimensions are unchanged. All 376 protected main/PROTOTYPE files are byte-identical. All main-document TeX inputs resolve.
