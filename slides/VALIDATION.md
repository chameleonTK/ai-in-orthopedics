# RESPONSIBLE AI integration — 30 November 2026

Current deck: **112 pages**. `main-ch7.pdf` pages **77–94** (18 slides, supplied designs 02–19) replace previous main PDF pages **94–100** and occupy final main PDF pages **94–111**. The existing divider stays at page 93; the original Key Takeaways moves from 101 to 112. The Siriraj introduction stays at page 92.

Validation:

- Official `build_check.py`: exit 0, CLEAN, 112 pages. Its inline-frame counter is 90 because 22 frames are supplied through existing inputs; the PDF count and page mapping were verified separately.
- All 112 mapped pages passed a 60-DPI pixel comparison, masking only the page-number corner, and extracted-text and source-link URL/rectangle comparisons. This includes all 94 retained main-deck pages and all 18 imported chapter 7 pages. No differences were found.
- Visually inspected all 18 source slides and all imported final slides, plus their section and closing transitions. Copied the chapter 7 title template locally to preserve its original triangle placement and typography; notes, wording, figures and source links are unchanged.
- All 119 pre-integration main-source comment lines are retained verbatim and in order. The source prefix before the replaced range and final Key Takeaways suffix are byte-identical. `main-ch7.tex` and `main-ch7.pdf` remain byte-identical to their pre-integration copies.
- Refreshed `presentation-overleaf.zip` with the integrated source and NRCT image assets (196 files). Archive integrity passed. An extracted copy independently compiled with XeLaTeX to 112 pages with identical full-deck extracted text and no overflow or missing glyph warnings.

Temporary comparison evidence: `/private/tmp/orthopedics-ch7-integration/preservation.json`. Independent package build: `/private/tmp/orthopedics-ch7-package/`. The current page map is in `README.md`.

---

# PROTOTYPE and DEVELOP integration — 30 November 2026

Current deck: **101 pages**. Ranges below refer to the pre-integration PDFs, not shifted intermediate page numbers.

| Source / action | Original main pages replaced | Final main pages |
|---|---|---|
| `main-ch5.pdf` pages 55–70 (16 slides) | 53–59 | 53–68 |
| `main-ch6.pdf` pages 66–86 (21 slides) | 62–72 | 71–91 |
| New Siriraj One / Siriraj AIR introduction | Additional page | 92 |

The original PROTOTYPE divider/gallery remain at 51–52. The original DEVELOP divider/gallery move to 69–70, and the original RESPONSIBLE AI section moves to 93–101. Both chapter comparison sources and PDFs are byte-for-byte unchanged.

Validation:

- Official `build_check.py`: exit 0, CLEAN, 101 pages. Its inline-frame counter reports 79 because chapter 6 frames and an existing research frame are supplied through inputs; the compiled PDF count and explicit page map were checked separately.
- At 60 DPI, all 63 retained original pages and all 37 imported chapter pages match their source PDF renders pixel-for-pixel after masking only the page-number corner. All 100 final comparisons passed.
- Inspected source contact sheets for every imported slide; final render fidelity was checked against them. Inspected the new Siriraj slide at full render size and refined its takeaway to one line. No overflow, missing glyph, undefined citation/reference or structure warning.
- All 103 original main-source comment lines are preserved verbatim and in order. The source prefix before the first replacement and the full RESPONSIBLE AI suffix are unchanged.
- The Siriraj slide includes two clickable supplied source URLs, verified through PDF annotations. The institutional article names SiAiR, established in 2019; the slide distinguishes projects in clinical use, ready for transfer, and under development. Source provenance is in `siriraj-source.md`.
- Refreshed `presentation-overleaf.zip` (194 source/asset/documentation files). ZIP integrity passed. An extracted copy compiled independently with XeLaTeX to 101 pages, with identical full-deck extracted text and no overflow or missing glyph warnings. Packaged TeX and visual/font assets match the workspace.

Temporary verification evidence: `/private/tmp/orthopedics-merge-baseline/` and `/private/tmp/orthopedics-package-check/`. Source page ranges are documented in `README.md`.

---

# Filename correction and unused-code cleanup — 25 November 2026

Current deck: **82 pages**, preserved against the user-supplied `main.backup.pdf`. The records below this section describe historical revisions and retain their original page numbers and evidence paths.

- Renamed 13 active research fragments to match their current PDF page and updated only their active inputs. The full mapping is in `README.md`.
- Preserved all original comments in the 44 retained TeX files. All 43 retained TeX assets are byte-for-byte identical to their corresponding pre-cleanup files, accounting for renames. Other assets, fonts, licenses, and provenance files are unchanged.
- Preserved the commented-out slides and their original `page-37.tex`, `page-38.tex`, `page-40.tex`, and `page-45.tex` dependencies. All active and commented literal include paths resolve.
- Removed 1,807 historical build files (204.1 MiB), three obsolete generation/revision scripts, two unreferenced research fragments, disposable root LaTeX outputs, three unused macro definitions, and five unused color aliases. Shared template code and helpers referenced by retained comments remain available.
- Added local ignore rules for generated files. Fresh validation outputs were kept outside the source folder; older build evidence paths in the historical records below no longer exist.

Validation results:

| Check | Result |
|---|---|
| Official `build_check.py`, fresh XeLaTeX build | Exit 0, CLEAN, 82 pages |
| Full-deck rendered comparison at 144 DPI | All 82 pages pixel-identical to backup |
| Extracted text and page dimensions | Identical to backup |
| Annotations, including rectangles and targets | All 221 identical to backup |
| Named destinations | All 173 identical to backup |
| Extracted Overleaf archive, independent XeLaTeX build | Exit 0, 82 pages; same full PDF comparison passed |
| Retained comments, asset bytes, and protected files | Unchanged |

Visually inspected the rendered research pages and section transitions on contact sheets covering pages 19–42. No presentation wording, notes, layout, or page order changed. PDF metadata and internal identifiers may differ. `git diff --check` reports one inherited whitespace-only line in `page-31.tex`; that fragment is byte-identical to its previous descriptive filename and its formatting was deliberately preserved.

Backup SHA-256, unchanged: `2e5ef3b98709a3d5956436899f1fa4e7a1763a4197c15786374b8fc60ec857df`.

Compiled `main.pdf` SHA-256: `accea94008b8a25e37775357f3f0fb392c87aa655c3cf3665d9677a87c8e372c`.

---

# RESEARCH pages 37–45 inserted — 25 November 2026

Added the nine approved continuation pages immediately after existing page 36. The deck now has **87 pages**. All 78 original slides remain, with the original AUTOMATE divider moving from page 37 to page 46. Revised research pages 21–45 now implement the full six-stage plan. The added topics are design and estimand, data definition and synthetic code checks, linked research notes, manuscript claims and citations, preliminary AI critique, journal verification, AI-use disclosure, and the final research record.

Each new page was implemented by a medium-effort agent. A separate high-effort reviewer checked the supplied plan and `03-research/report/main.pdf`, verified original study and policy sources, and individually inspected all nine insertions at 200 dpi. Fixes resolved table leading, graph connectors, paragraph spacing, candidate-journal checklist alignment and declaration fit. Study samples and endpoints remain separate; historical citation-error findings and ICLR review metrics are not presented as current orthopedic performance. The adjusted synthetic +4-point result retains its −2 to +10 confidence interval and 82/100 observed outcomes. AI-use locations remain explicitly possible and subject to current journal policy. Review: `build/research-pages-37-45/check-notes.md`.

Final official `build_check.py`: **exit 0, CLEAN, 87 pages**, with no overflow, missing glyph, undefined citation/reference or structural warning. The extracted Overleaf archive independently compiled with XeLaTeX to 87 pages and its entire PDF text matches the delivered deck. All compiled source and asset bytes match the archive inputs. Numerical anchor checks passed. Evidence: `build/research-pages-37-45/final-build-check.log`, `package-validation.json` and `pdf-links.txt` (29 public links on the new pages).

Source comparisons confirm all **78 original frame bodies, original comments and prior editable figure assets are byte-for-byte preserved**. Extracted-text and all-page 30-dpi comparisons confirm the original pages are unchanged apart from their page-number labels after the insertion. Original pages 1–36 retain their numbering; original pages 37–78 are now 46–87. The pixel audit masks only the page-number corner for shifted pages. Audit and complete page mapping: `build/research-pages-37-45/preservation-audit.json`.

The new pages reuse `assets/figures/research/components.tex`, the existing palette, fonts, logos, research tracker and journey footer. The final pipeline follows page 21's layout. Two public entry-interface screenshots are documented in `assets/figures/research/IMAGE-SOURCES.md`; no manuscript, email address, title or abstract was submitted. No live journal matching, manuscript review or analysis experiment is claimed. No report figure was cropped and no requested page was split. Source plan: `plan-pages-37-45.md`.

Current PDF SHA-256: `6ad1eda246a91a0ba45320a633814fcb2b8f29be43b98365ebf57d88f28a34bf`.

---

# RESEARCH pages 21–36 redesign — 25 November 2026

Implemented the supplied approved plan as 16 one-for-one replacements. The deck remains **78 pages**. The revised opening maps all six research stages, compares the nine principal tools, and teaches QUESTION, SEARCH and STUDY-LEVEL EVIDENCE using the synthetic TKA rehabilitation example. The working target is patient-reported function at 12 months; the synthetic 3-month study and impossible 31/30 cell remain explicitly flagged teaching examples on page 36. Later plan pages 37–45 were outside this request.

Each page was implemented by a medium-effort subagent. A separate high-effort reviewer validated the content against `03-research/report/main.pdf`, the approved plan and original studies, and individually inspected all 16 pages at 200 dpi. Corrections resolved table wrapping, title clearance, the Gemini Notebook prompt and human-check overflow, tool-logo clearance, and study-scope labels. The STORM p-values are explicitly identified as paired tests of scores. The extraction study configurations and endpoints remain separate; neither study is presented as validating Gemini Notebook or orthopedic extraction. Detailed review: `build/research-pages-21-36/check-notes.md`.

Final official `build_check.py`: **exit 0, CLEAN, 78 pages**, with no overflow, missing glyph, undefined reference/citation or structural warning. The full source archive compiled independently with XeLaTeX to 78 pages; its entire extracted PDF text matches the delivered PDF. All compiled source and asset bytes match the archive inputs. Checks: `build/research-pages-21-36/final-build-check.log` and `package-validation.json`.

Source, extracted-text and all-page 30-dpi rendered comparisons confirm that **only pages 21–36 changed**. The other 62 source frames and rendered pages are unchanged; all 80 original main-source comments remain verbatim and in order. No report, guideline or previous figure source was edited. Audit: `build/research-pages-21-36/preservation-audit.json`.

The revised pages reuse the palette, fonts, local tool identities, `03 / RESEARCH` footer and seven-level tracker. Their shared six-stage research tracker and editable diagrams are in `assets/figures/research/`. Public STORM/Co-STORM, Consensus and Connected Papers interfaces and the ResearchRabbit vendor illustration have explicit provenance in `assets/figures/research/IMAGE-SOURCES.md`. Their crops illustrate tool entry points; the TKA queries and matrix are instructional examples, not completed live searches or extractions. No report figures were cropped, added frames or split outline rows were required. The revised section retains 45 clickable public-source links.

Current PDF SHA-256: `c44e53e58f8d0d09289f21042c598470cae6ca8255b2db45ec48ffba29a59589`.

---

# INTEGRATE pages 15–18 redesign — 15 November 2026

Implemented the approved `plan-pages-15-18.md`: four feature columns with existing tool logos; three artifact risks with independent checks; paired patient-handout/scientific-figure panels; and the published, explicitly retracted rat illustration alongside Ajmera et al.'s separate 24-image study. The two 24/24 findings retain their annotation and research-paper-usability endpoint labels and historical study scope. The rat image and caption link to the requested Frontiers statement. Revised-page citations and notes use only public primary sources, including published papers, official public product documentation, professional guidance, and the publisher statement.

Official build checker: **exit 0, CLEAN, 78 pages**. Independent visual review passed all 13 fresh contact sheets and the four revised pages at high resolution. Source, extracted-text and all-page rendered comparisons confirm that **only pages 15–18 changed**. All existing main-source comments and all source bytes outside the four replacement frames are preserved. PDF URL extraction confirms the clickable Frontiers and PubMed links. Checks: `build/integrate-pages-15-18/preservation-audit.json`, `build/integrate-pages-15-18/pdf-links.txt`; visual review: `build/integrate-pages-15-18/check-notes.md`.

The four layouts are native editable TikZ assets. The rat image is reproduced without alteration from the publisher's original Figure 1 and was visually matched to the user's example; provenance: `assets/figures/frontiers-retracted-rat-2024-source.md`. No frame was added, removed or split. The four-column tool identities reuse existing local assets.

Current PDF SHA-256: `93318ed5f5e8e229c129950269019b9c3f44f2f0dd79e6b25ffede262c589d6a`.

---

# Page 12 reference workflow - 15 November 2026

Redrew the six-stage workflow as rounded cards with editable line icons, pale blue inset text panels, blue connectors, two human review gate loops, and a solid blue human-conclusion card. The typography, colors and outlines follow page 11. The three requested synthetic knee-OA teaching-note passages and the visible Source line are removed; the independent-verification reminder remains.

Official build checker: **exit 0, CLEAN, 78 pages**. Visually reviewed the final 1800-pixel page render after correcting the first card's text clearance. All-page text and 30-dpi rendered comparisons confirm that only page 12 changed; page 11 and all other pages are unchanged. The main TeX source is byte-for-byte unchanged, and the edited figure contained no comments. Checks: `build/page-12-workflow/build-check.log`, `build/page-12-workflow/preservation-audit.json`, and `build/page-12-workflow/final-12.png`.

Current PDF SHA-256: `6563399ff475f5f45f938954fc01d6869f5d46aab87e6ffceb078b5d84deeb91`.

---

# Page 11 title and layout correction - 15 November 2026

Restored the slide title "A structured prompt makes AI outputs easier to inspect". The bold heading "Example prompt: Preparing an orthopedic journal club" sits above the prompt example, outside its border. Both left and right component boxes are 27 mm wide and use the same text widths and typography; their icons align at the top with the text. The three reminder boxes are now narrower (22 mm) and shorter (10, 10 and 12 mm). All seven prompt instructions and the final red cross/NOT/Establish Truth wording remain intact.

Official build checker: **exit 0, CLEAN, 78 pages**. Visually reviewed the final 1800-pixel render. A raster spacing audit measures 1.510 mm between the main title and example heading, 1.522 mm between the heading and prompt box, more than 1.5 mm minimum ink clearance in every component box, and 1.943 mm minimum prompt-text clearance. Source-frame, all-page text and all-page rendered comparisons confirm that only page 11 changed. All existing comments and seven prompt instructions are preserved verbatim. Checks: `build/page-11-layout-correction/build-check.log`, `build/page-11-layout-correction/spacing-audit.json`, `build/page-11-layout-correction/check-notes.md`, and `build/page-11-layout-correction/preservation-audit.json`.

Current PDF SHA-256: `0eaf318ebe3f8d2c44cc1a4469dd9d6374573c5d9ce44f31131dff15f583e2b1`.

---

# Page 11 orthopedic journal-club prompt - 15 November 2026

Replaced the previous guideline-summary example with the user-supplied seven-part journal-club prompt and changed the slide title to "Example prompt: Preparing an orthopedic journal club". Every instruction and callout description uses the supplied wording. Output structure now has its own highlighted paragraph and connector. Presenter notes describe the new teaching example. The three stacked inspectability reminder boxes and tight label spacing are retained. No research paper was summarized and no study findings were added.

Official build checker: **exit 0, CLEAN, 78 pages**. The body remains 7 pt, with compact paragraph padding and gaps. Visually reviewed page 11 at 1800 pixels wide. All seven instructions were checked against the supplied text in both source and extracted PDF. Source-frame, all-page PDF text, and all-page rendered comparisons confirm that only page 11 changed. All existing source comments are preserved verbatim. Checks: `build/page-11-journal-club/build-check.log`, `build/page-11-journal-club/check-notes.md`, and `build/page-11-journal-club/preservation-audit.json`.

Current PDF SHA-256: `c7d73f27b60a50a069a0f60cd77f9933f44c6fd3ea971deb03bcf88a6891a3e4`.

---

# Page 11 compact labels - 15 November 2026

Removed "Example prompt (orthopedics)", its blue title band and terminal icon, and shortened the central outline to fit the remaining content. Reduced the heading-to-description gap in all seven side cards from 1.2 mm to 0.2 mm. The final red box now shows a cross icon followed by "NOT" on its first line, then "Establish Truth" on its second line.

Official build checker: **exit 0, CLEAN, 78 pages**. Visually reviewed the 1800-pixel page render. All-page text and rendered comparisons confirm that only page 11 changed. Existing comments remain verbatim. Checks: `build/page-11-compact/build-check.log`, `build/page-11-compact/check-notes.md`, and `build/page-11-compact/preservation-audit.json`.

Current PDF SHA-256: `f083aa081cfcf1d3758efce9160989b6a870bda861fe9ec76b3a6e404919d78b`.

---

# Page 11 spacing and stacked boxes - 15 November 2026

Replaced the single inspectability caution with three vertical boxes: "A well-formed prompt" -> "improves inspectability" -> "not establish truth". The final box uses red text and border, a pale red background, and a cross icon. Prompt sections now use uniform 1 mm gaps and consistent padding; the side-card icons and text are vertically centered, with consistent heading-to-description spacing.

The official build checker passed: **exit 0, CLEAN, 78 pages**. Visually reviewed page 11 at 1800 pixels wide. An all-page rendered comparison at 30 dpi and extracted-text comparison confirm that only page 11 changed. Existing source comments remain verbatim. Detailed checks: `build/page-11-spacing/build-check.log`, `build/page-11-spacing/check-notes.md`, and `build/page-11-spacing/preservation-audit.json`.

Current PDF SHA-256: `05cf760f3d167b249b0995cb120170c448fe7f70240c214d20a091f1a6678fc0`.

---

# Page 11 diagram update - 15 November 2026

The 78-page deck now uses the supplied annotated diagram on page 11: four component cards on the left, the example prompt in the center, three component cards on the right, and the inspectability caution at the far right. The Constraints connector points to the constraints paragraph, Output structure points to the requested columns, and the crossed-out prompt-ranking study panel is omitted. The prompt follows the supplied clinical-team example, with "not stated" for missing items and "uncertain" for unclear strength. The instructional-adaptation caption, visible source line, and "Structured prompt (7 components)" summary are removed. The diagram remains editable TikZ.

The official build checker passed: **exit 0, CLEAN, 78 pages**. Page 11 was rendered and visually reviewed at 1800 pixels wide. A source-frame comparison, extracted PDF text comparison, and rendered comparison of all 78 pages at 30 dpi confirm that only page 11 changed. All existing source comments are preserved verbatim. Checks: `build/page-11-diagram/build-check.log` and `build/page-11-diagram/preservation-audit.json`.

Current PDF SHA-256: `3216359a0a699ad036868a101055f182a8a88511994079bee02c5e25c9654789`.

---

# Current validation — 77-page deck

Updated 15 November 2026. Former PDF pages 8–13 are consolidated into three visual ASK slides on current pages 9–11, using `01-ask/report/main.pdf` and the supplied teaching plan/images. Six new tools galleries follow the functional checkpoint dividers: ASK 8, INTEGRATE 13, RESEARCH 19, AUTOMATE 37, PROTOTYPE 48 and DEVELOP 57. The opening overview stays on page 6; Responsible AI remains the shared safety rail. Total: one cover, 69 content frames and seven checkpoint pages, all with presenter notes.

Official `python3 /Users/imtk/.codex/skills/report-to-slides/scripts/build_check.py slides/main.tex`: **exit 0, CLEAN, 77 pages**. The checker reviewed all 13 fresh contact sheets, covering every page, and individually inspected the nine new/revised pages plus the cover. Corrections resolved prompt connector/label clearance, long titles, endpoint labels, gallery caption spacing, human-gate word breaks, and the chain example/caution separation. Final renders have no clipping or overlap. Detailed review: `build/revision-2026-11-15/check-notes.md`.

The source audit confirms that all 68 unaffected original frames are byte-for-byte unchanged and all existing code comments are preserved verbatim and in order. There are exactly six new tools pages, seven dividers and 77 note commands. No report or guideline source was edited. Audit: `build/revision-2026-11-15/preservation-audit.json`; actual sequence: `build/revised-frame-map.json`.

The study panels retain distinct Dagher vignette and McCavitt citation endpoints. Seven prompt components visibly adapt the report's six fields. The chain has six stages, two human gates, a synthetic knee-OA teaching-note example, and the visible independent-verification caution. Nonclinical benchmark and proposed-workflow limits remain in notes. Resident independent-first reasoning is retained in notes; original-source verification recurs across the three ASK slides and preserved Responsible AI material. No new model-capability or clinical-validation claim was added.

All nine new figures are editable native TikZ; no report figure was cropped and no generated raster diagram was introduced. Galleries reuse the existing official identity assets and recorded provenance. MedSAM2 has its own logo; Medical SAM 2 and MedSAM3 retain separate exact text identities. Gemma and ThaiLLM marks remain identified as family marks. Full source and page mapping: `build/revision-2026-11-15/revision-outline.md`.

The extracted Overleaf source package also compiled independently with XeLaTeX to 77 pages. Its complete extracted PDF text matches the delivered PDF; no overflow, missing glyph or undefined reference/citation was found in the packaged build.

Current PDF SHA-256: `7a91431bc793118b6731b555d2fc8d89c1366df30cb22892815590c6fe9b5373`.

---

# Historical validation — 74-page deck

Updated 14 November 2026 for the requested opening-page revision. Page 4 keeps its diagram and has no active level. Removed former pages 5–7 and inserted two replacements: page 5 follows the supplied output/consequence diagram; page 6 contains the two-column Level/Tools table and a separate Responsible AI safety rail. Pages 4–6 all retain the standard neutral tracker. The first ASK checkpoint is page 7.

Official `build_check.py slides/main.tex`: exit 0, CLEAN, 74 pages. Visually reviewed pages 4–7, including the new diagram, tool labels and logos, sidebar, neutral trackers, and restored ASK highlight. Exact frame comparison confirms original frames 1–4 and 8–75 are unchanged; every existing source comment is preserved verbatim. Only the level-setting command before page 4 changes outside the three replaced frames. The deck has one cover, 66 content slides, and seven checkpoint pages.

Logos are embedded local files from official sources; `assets/logos/sources.json` records provenance. Family marks identify MedGemma and ThaiLLM's medical strand; Medical SAM 2 and MedSAM3 retain exact text names where no standalone logo was published. No model capability or clinical validation claim was added. Both new slides retain presenter notes and source context.

Current PDF SHA-256: `106ba25370851339b2837902ef59984b9377bb3363a0f692713f475c99a7821d`.

Follow-up: removed the four numbered risk factors from page 5; restyled both page 6 tables to match pages 8–9; added Hermes Agent; removed Scopus from the overview; added the reviewer S mark and color ThaiLLM logo matching the supplied references. Official build check remains CLEAN, 74 pages, exit 0. Visually reviewed the two updated pages and confirmed the table rules, logo visibility, labels, and neutral tracker.

---

# Historical validation — 75-page deck

Added user-requested audience-question pages 2–3 on 13 November 2026. Page 2 contains only the large centered question; page 3 repeats it with the six supplied prompts in rounded bubbles. Both retain the standard content footer, with no active checkpoint. The prior page 2 is now page 4 and retains its ASK highlight. All remaining original slides keep their order.

Official `build_check.py slides/main.tex`: exit 0, CLEAN, 75 pages. Visually reviewed pages 2–4: Thai text, bubble spacing, centered question, neutral footers and restored highlighting fit cleanly. The two user-supplied discussion slides have notes and intentionally omit a research source line. The deck now has one cover, 67 content slides and seven checkpoint pages. The following record describes the earlier full-deck review and subsequent cover changes; its old page references precede this insertion.

Current PDF SHA-256: `2a7c6b531197756d3e2a06474afb355c9b65e388164cd47c55b5a50aa56beeb5`.

---

# Final validation — expanded deck

Reviewed 13 November 2026 against all 42 pages of `presentation.md`, the headings/topic lists in `AI in Orthopedics.docx`, all seven research reports and the supplied guideline. The initial 50-frame review is superseded by this 73-frame validation.

**PASS: 73 pages — one cover, 65 content slides and exactly seven checkpoint title pages.** Every content slide has a source line and the complete seven-mode tracker. All 73 frames have presenter notes. The final frame is titled **Key Takeaways**. No References slide was added.

Final official command:

```bash
python3 /Users/imtk/.codex/skills/report-to-slides/scripts/build_check.py slides/main.tex
```

Exit code **0**: `CLEAN: no overflow, missing glyph, undefined citation/reference, text-heavy frame, or structure problem.`

Final PDF SHA-256: `9d5212c2dc483c9087159c4c8892c35b2c57121cc0070c458a9dde8b0b003d75`.

## Visual review

Reviewed all 13 contact sheets, covering every page 1–73, after the substantive corrections. Opened dense or questionable layouts individually: pages 20, 25, 27, 30, 31, 43, 48, 57, 60, 62, 63 and 64. Page 43 was also inspected at 160 dpi. Reopened page 36 after the final one-line agent-card clarification; its longer card fits cleanly. Checked titles, tables, practical menus, prompt/data/acceptance examples, TikZ labels, source lines, footline clearance, Thai cover and named tools. No clipping or overlap remains. All non-cover trackers were also confirmed in extracted final PDF text. Small source/tracker labels retain the guideline caption hierarchy.

## Final QA corrections

| Final page | Change and reason |
|---|---|
| 20–21 | STORM explicitly supports viewpoint/question refinement; Consensus separately discovers candidate studies; corresponding source links updated |
| 24 | Honest illustrative-matrix title, avoiding a promise that the exercise itself displays cell locators; schema remains on page 25 |
| 26, 33 | Correct corporate source labels to AHRQ and JBJS |
| 32 | Add timing to journal-shortlist checks |
| 36 | Expose goal, plan and subtasks in the agent card |
| 43 | Add misleading-citation acceptance case required by the plan |
| 48 | Expose the DOCX sepsis-screen candidate while retaining exact-rule/version/units boundaries; no score or recommendation supplied |
| 52 | Include source/version and data flow in clinician handoff evidence |
| 57 | Expose views/sites/devices/age/severity/implant coverage |
| 60 | Keep faster reading distinct from a nonsignificant AUC change and from patient outcomes |
| 61 | Add the source MedSAM3 preprint link |
| 62 | Explicitly exclude later PROMs/readmission from predictor inputs |

These changes are recorded in `outline.md`. No page was added, split or removed during final QA. The earlier content expansion added 23 frames and made the research-packet frame contain all eight artifacts.

## Coverage and evidence boundaries

`coverage-verification.md` supplies the current **42-row plan-to-slide map** and grouped DOCX-to-slide map. All 42 planned teaching topics and all major DOCX topic groups are included. Research and agent work retain 16 and nine content slides respectively. Practical menus, the full matrix schema, provisional-gap comparisons, linked notes, manuscript/mentor workflow, dated JBJS scope, action classes, independent acceptance cases, handoff ownership, task/metric menu, multimodal inputs and concrete privacy examples are audience-visible.

Source spot checks include the supplied guideline prompt, 12-month TKA question and synthetic matrix, source research-gap framework, exact PROMIS fixture, synthetic scheduling contract, patient-coverage/annotation process, prevalence arithmetic, distinct reader-study endpoints and decision-time leakage example. The frame counts, source counts and notes were checked against actual `main.tex` and PDF pages rather than inferred from file existence.

Product, policy and model-status details retain their reports' dated scope. Full current JBJS policy, Connected Papers mechanism, MedSAM3 release/clinical status and Medical ThaiLLM identity are not newly certified. Siriraj's non-orthopedic service comparison is included with the primary-source record in `siriraj-source.md`; current 610-site, NHSO and certification assertions remain unverified and unasserted. Synthetic examples are not patient data, deployment results or validated applications. Optional secondary anecdotes and social/video links were not converted into unsupported evidence.

## Illustrations and scope

**Cropped figures: none. Skipped plan topics: none.** Native editable safety-rail and patient-partition TikZ remain in `assets/figures/`; other report concepts use native diagram reflows, cards or table excerpts. No report-PDF screenshots, new clinical images, invented patient results or claimed tested applications were introduced. Detailed secondary report illustrations not selected remain listed in the historical outline; major topic coverage is documented separately in the current verification matrix.

## Page 1 typography update — 13 November 2026

Reduced the English cover title from 27 pt to 22 pt and kept “an AI-Powered Orthopedic Surgeon” on one line. Replaced the cover detail with “From Asking AI → Using AI → Working with AI → Building with AI”. Rebuilt all 73 pages with the official build checker (exit 0, CLEAN) and visually inspected the updated cover at 1600 pixels wide; no clipping or overlap.

### Follow-up cover sizing

Increased the cover title to 26 pt with 0.16 em word gaps. The full second title line remains unbroken. Official build checker: exit 0, CLEAN, 73 pages. Visually inspected the revised cover at 1600 pixels wide; no clipping or overlap.

### Cover top spacing and emphasis

Moved the English title down 5 mm to increase its top margin. Used regular title text with bold AI-Powered for visible emphasis; retained 26 pt sizing, tight word spacing and the unbroken second line. Official build checker: exit 0, CLEAN, 73 pages. Visually inspected page 1 at 1600 pixels wide; no clipping or overlap.

### Responsible AI keyword update

Renamed the seventh checkpoint to RESPONSIBLE AI in the cover tracker, all footer trackers, section label, checkpoint title and presenter notes. Updated the matching guideline and outline. Official deck build checker: exit 0, CLEAN, 75 pages. Visually inspected cover, neutral footer, checkpoint divider, active footer and final slide; the longer label fits. The guideline also compiles successfully.

### Page 4 ascending capability diagram

Replaced the page 4 diagram with six ascending blue cards and native editable line icons, using the six user-provided descriptions. The lower bar contains the requested capability/autonomy/risk/governance sequence. Corrected taskand to task and in the supplied title. The title fits one line. Visually inspected the revised page, including at 1800 pixels wide, and refined body line breaks to keep text inside the cards. Final official build checker: exit 0, CLEAN, 75 pages.


### Tool-gallery cleanup and decoration — 15 November 2026

Removed visible Source lines from all six tool galleries (pages 8, 13, 19, 37, 48 and 57) and the Examples named captions wherever present. Source provenance and presenter notes remain available. Enlarged the logos and cards on the sparse ASK, AUTOMATE, PROTOTYPE and DEVELOP pages; added pale blue curved backgrounds, a fine lower curve and a dot pattern. Refined the ThaiLLM card to fit its two-line label.

Official build checker: exit 0, CLEAN, 77 pages. Visually inspected all six changed pages and rechecked the final DEVELOP layout. Pixel comparison at 100 dpi confirms the other 71 pages are identical to the pre-edit PDF. Refreshed the existing Overleaf archive with the six edited gallery sources and this validation record.

Final PDF SHA-256: `846e031cc279ddefdf0ceb1a3dfa359d18cb03abe739e7da61731fec07df7107`.


### Page 57 model-card cleanup — 15 November 2026

Removed the MedSAM2 card, the two Text identity labels and the ThaiLLM medical strand label. Retained the ThaiLLM logo and arranged the four remaining cards in a balanced two-by-two grid. Removed the obsolete MedSAM2 sentence from this frame's presenter note. Official build checker: exit 0, CLEAN, 77 pages. Visually checked page 57; pixel comparison confirms all other 76 pages are unchanged. Updated the Overleaf archive.

Final PDF SHA-256: `323ddb565a700907563990c1ec5905b3491ae57a1104e2c0d8e709955a7fee92`.


### SKELEX and MedSigLIP additions — 15 November 2026

Added SKELEX and MedSigLIP to the DEVELOP row on page 6, the six-card DEVELOP gallery on page 57 and the exact-provenance table on page 65. Updated presenter notes, outline and identity documentation. Official sources checked: https://github.com/skhoha/SKELEX and https://developers.google.com/health-ai-developer-foundations/medsiglip/model-card. Both new gallery names link to their official sources; the provenance table describes source functions and local validation limits. Existing gallery cleanup is preserved.

Reduced table type and row spacing on page 65 and used left-aligned columns to fit the two new rows without overflow. Official build checker: exit 0, CLEAN, 77 pages. Visually inspected final pages 6, 57 and 65. Pixel comparison confirms all other 74 pages are unchanged. Refreshed and verified the existing Overleaf archive.

Final PDF SHA-256: `01278c38b8ba44821e01e52a54b1abd002ee9c635b3eefea210a53fd1771e9f1`.


### Page 9 split into practical uses and research findings — 15 November 2026

Replaced former page 9 with page 9, Six practical use cases, and page 10, Research findings. All six full descriptions follow the user's text. The separate research page displays Dagher's 100-vignette denominator, 90/100 AAOS agreement, 78/100 attending-plan agreement and patient-factor/severity/progression limitation; McCavitt's 2,556 citations, 7.9% fabrication, 1.1% overlap and 88.2% advice-clarity result; and the central independent-verification message. Preserved source links and separated the presenter notes by topic.

Official build checker: exit 0, CLEAN, 78 pages. Visually inspected final pages 9 and 10, including card text, statistic labels, caveats, central message, source lines and footer spacing. Pixel comparison of all 76 preserved pages passes after excluding the page-number corner; original pages 10–77 now occupy 11–78. Updated the README, outline, coverage record, current frame map and Overleaf archive.

Final PDF SHA-256: `becf6c8ccaa25ad042841194eb9a067f75944d6494352af31f881613846adf92`.


### Pages 9–10 title and caption cleanup — 15 November 2026

Changed the two titles to sentence-style teaching messages with the same 18/21 pt title treatment used on the neighboring ASK page: Conversational AI supports practical orthopedic work; AI agreement and clarity still require verification. Removed the visible source line from page 9 and Separate studies and endpoints from page 10. Retained the two linked study citations on page 10 and provenance in presenter notes. Updated the current frame map.

Official build checker: exit 0, CLEAN, 78 pages. Visually inspected both final pages. Extracted-text comparison confirms only pages 9 and 10 changed. Refreshed and verified the Overleaf archive.

Final PDF SHA-256: `df40ff9fd1953b5255beac4bf02dd6be9c184b65ac12bc1bb57d7b94c2ad9a31`.


### Pages 9–10 concise visual refresh — 15 November 2026

Reworked page 9 into a three-column, two-row grid of six editable line-icon cards with action headings and short captions. Simplified page 10 to two colored study panels with four large metrics, sample sizes and one verification takeaway. Updated its title to AI agreement does not replace verification. The full descriptions, study limitations and 88.2% advice-clarity result remain in the unchanged presenter notes; linked study citations remain visible.

Official build checker: exit 0, CLEAN, 78 pages. Visually inspected both final pages for spacing, legibility and overflow. Page 10 extracted text decreased from 129 to 61 words, including title, footer and sources. Pixel comparison at 100 dpi confirms that all other 76 pages are identical to the pre-edit PDF. Source comparison confirms that existing code comments and presenter notes are unchanged. Updated the current outline, coverage record, frame map and Overleaf archive. Verification record: `build/pages-9-10-refresh/verification.json`.

Final PDF SHA-256: `6e817022c21d09d52e473e06a53bedb2b4d8e3774a76473513b608aac518e33f`.


### Page 10 positive-finding / caution hooks — 15 November 2026

Reordered the two study panels and gave each a positive result followed by a warning. Left: 228 AI-generated hip-fracture management recommendations; 88.2% of advice rated excellent for clarity; 7.9% fabricated citations, with the separate denominator of 2,556 citations visible. Right: 90/100 selected-AAOS-guideline agreement in 100 orthopedic vignettes; errors integrating patient factors and assessing disease severity and progression. The 78/100 and 1.1% secondary endpoints remain in the unchanged presenter notes. Study counts and the clarity endpoint were checked against `01-ask/report/_p2.tex`, line 229.

Official build checker: exit 0, CLEAN, 78 pages. Visually inspected the final page at 1600 pixels wide and refined statistic captions to avoid awkward breaks. Pixel comparison at 100 dpi confirms that only page 10 changed; `main.tex`, presenter notes and all other 77 pages are unchanged. Updated the current outline, coverage record and Overleaf archive. Verification: `build/page-10-hooks/verification.json`.

Final PDF SHA-256: `96e340dc4197a05799f1df0cb697f6c51ec4f3b2b4f8b53d4d6f9e60c153737d`.


### Page 10 physician-plan agreement — 15 November 2026

Added 78/100 agreed with physician's plan immediately below the 90/100 selected-AAOS-guideline result in the right panel. Resized and aligned those two agreement rows to retain the existing caution box. Preserved all other figure wording, presenter notes and code comments.

Official build checker: exit 0, CLEAN, 78 pages. Visually inspected page 10 at 1600 pixels wide; both result rows and the caution fit without overlap. Pixel comparison at 100 dpi confirms that only page 10 changed. Updated the outline, coverage record and Overleaf archive. Verification: `build/page-10-physician-plan/verification.json`.

Final PDF SHA-256: `335bd0f6a389028ea681ce6b8ac7d6936e8fd079ec74004cb59992091f65bdc9`.


### Page 10 spacing refinement — 15 November 2026

Expanded the panels upward to create more room between their headings, sample descriptions and results. Increased separation between the 90/100 and 78/100 rows, aligned statistic captions, increased caption and caution line spacing, and enlarged both caution backgrounds for padding. All visible wording, presenter notes and code comments are preserved.

Official build checker: exit 0, CLEAN, 78 pages. Visually inspected page 10 at 1600 pixels wide. Pixel comparison at 100 dpi confirms that only page 10 changed. Refreshed the Overleaf archive. Verification: `build/page-10-spacing/verification.json`.

Final PDF SHA-256: `c1743ebaa7be7f3c9b06d13b82599539fef946e61f07b50dbf9effd70c7e0a1b`.
