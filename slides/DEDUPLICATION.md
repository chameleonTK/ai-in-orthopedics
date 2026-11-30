# Slide source cleanup

`slides/main.tex` remains the main document. Its current AUTOMATE definitions, comments, slide order, and formatting are unchanged. The older AUTOMATE comparison sources and their obsolete assembly/check scripts were removed. Historical review records and PDFs remain available.

At the first cleanup, Chapter 5 was deferred as requested. The later authorized cleanup of chapters 5–7 is recorded below.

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

## Chapters 5–7 cleanup

The selected chapter 5 and 7 slides were already inline in `main.tex`. The 21 active chapter 6 fragments (designs 02–22) were inserted verbatim in place of their inputs. Superseded comparison documents, unused comparison-only frames, preview/validation source copies and obsolete generation/check scripts were removed. The active slide selection and order are unchanged. Historical comparison PDFs, image assets, baseline PDF snapshots and review records are retained.

### Deleted files in this cleanup (83)

- `slides/main-ch5.tex`
- `slides/main-ch6.tex`
- `slides/main-ch7.tex`
- `slides/assets/figures/prototype-ch5/slide-01.tex`
- `slides/assets/figures/prototype-ch5/slide-02.tex`
- `slides/assets/figures/prototype-ch5/slide-03.tex`
- `slides/assets/figures/prototype-ch5/slide-04.tex`
- `slides/assets/figures/prototype-ch5/slide-05.tex`
- `slides/assets/figures/prototype-ch5/slide-06.tex`
- `slides/assets/figures/prototype-ch5/slide-07.tex`
- `slides/assets/figures/prototype-ch5/slide-08.tex`
- `slides/assets/figures/prototype-ch5/slide-09.tex`
- `slides/assets/figures/prototype-ch5/slide-10.tex`
- `slides/assets/figures/prototype-ch5/slide-11.tex`
- `slides/assets/figures/prototype-ch5/slide-12.tex`
- `slides/assets/figures/prototype-ch5/slide-13.tex`
- `slides/assets/figures/prototype-ch5/slide-14.tex`
- `slides/assets/figures/prototype-ch5/slide-15.tex`
- `slides/assets/figures/prototype-ch5/slide-16.tex`
- `slides/assets/figures/prototype-ch5/slide-17.tex`
- `slides/assets/figures/develop-ch6/retained-page-28.tex`
- `slides/assets/figures/develop-ch6/retained-page-44.tex`
- `slides/assets/figures/develop-ch6/retained-page-45.tex`
- `slides/assets/figures/develop-ch6/retained-page-46.tex`
- `slides/assets/figures/develop-ch6/slide-01.tex`
- `slides/assets/figures/develop-ch6/slide-02.tex`
- `slides/assets/figures/develop-ch6/slide-03.tex`
- `slides/assets/figures/develop-ch6/slide-04.tex`
- `slides/assets/figures/develop-ch6/slide-05.tex`
- `slides/assets/figures/develop-ch6/slide-06.tex`
- `slides/assets/figures/develop-ch6/slide-07.tex`
- `slides/assets/figures/develop-ch6/slide-08.tex`
- `slides/assets/figures/develop-ch6/slide-09.tex`
- `slides/assets/figures/develop-ch6/slide-10.tex`
- `slides/assets/figures/develop-ch6/slide-11.tex`
- `slides/assets/figures/develop-ch6/slide-12.tex`
- `slides/assets/figures/develop-ch6/slide-13.tex`
- `slides/assets/figures/develop-ch6/slide-14.tex`
- `slides/assets/figures/develop-ch6/slide-15.tex`
- `slides/assets/figures/develop-ch6/slide-16.tex`
- `slides/assets/figures/develop-ch6/slide-17.tex`
- `slides/assets/figures/develop-ch6/slide-18.tex`
- `slides/assets/figures/develop-ch6/slide-19.tex`
- `slides/assets/figures/develop-ch6/slide-20.tex`
- `slides/assets/figures/develop-ch6/slide-21.tex`
- `slides/assets/figures/develop-ch6/slide-22.tex`
- `slides/assets/figures/responsible-ch7/slide-01.tex`
- `slides/assets/figures/responsible-ch7/slide-02.tex`
- `slides/assets/figures/responsible-ch7/slide-03.tex`
- `slides/assets/figures/responsible-ch7/slide-04.tex`
- `slides/assets/figures/responsible-ch7/slide-05.tex`
- `slides/assets/figures/responsible-ch7/slide-06.tex`
- `slides/assets/figures/responsible-ch7/slide-07.tex`
- `slides/assets/figures/responsible-ch7/slide-08.tex`
- `slides/assets/figures/responsible-ch7/slide-09.tex`
- `slides/assets/figures/responsible-ch7/slide-10.tex`
- `slides/assets/figures/responsible-ch7/slide-11.tex`
- `slides/assets/figures/responsible-ch7/slide-12.tex`
- `slides/assets/figures/responsible-ch7/slide-13.tex`
- `slides/assets/figures/responsible-ch7/slide-14.tex`
- `slides/assets/figures/responsible-ch7/slide-15.tex`
- `slides/assets/figures/responsible-ch7/slide-16.tex`
- `slides/assets/figures/responsible-ch7/slide-17.tex`
- `slides/assets/figures/responsible-ch7/slide-18.tex`
- `slides/assets/figures/responsible-ch7/slide-19.tex`
- `slides/assets/figures/responsible-ch7/slide-20.tex`
- `slides/build-ch5/assemble.py`
- `slides/build-ch5/check_preservation.py`
- `slides/build-ch5/preview/preview.tex`
- `slides/build-ch5/validation/main-ch5.tex`
- `slides/build-ch6/preserve-baseline-pages.py`
- `slides/build-ch6/preview/preview.tex`
- `slides/build-ch6/render-review.py`
- `slides/build-ch6/verify-preservation.py`
- `slides/build-ch7/assemble.py`
- `slides/build-ch7/baseline-main.tex`
- `slides/build-ch7/check_preservation.py`
- `slides/build-ch7/preview-01-07.tex`
- `slides/build-ch7/preview-08-14.tex`
- `slides/build-ch7/preview-15-20.tex`
- `slides/build-ch7/preview-final.tex`
- `slides/build-ch7/validation/main-ch7.tex`
- `slides/finalize-ch6.py`

### Chapters 5–7 verification

XeLaTeX rebuild passed (112 pages). All 112 pages render pixel-identically to the existing main PDF at 36 dpi. Extracted text, 214 URL targets, 318 annotation rectangles and page dimensions are unchanged. The expanded main source is identical to the pre-cleanup source with the 21 DEVELOP inputs expanded verbatim. All retained TeX inputs resolve, including commented-out research inputs. The main and comparison PDFs and all retained non-code assets are byte-identical; the Overleaf archive was refreshed with the consolidated source and deletion record.
