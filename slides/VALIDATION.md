# Final validation — expanded deck

Reviewed 13 November 2026 against all 42 pages of `presentation.md`, the headings/topic lists in `AI in Orthopedics.docx`, all seven research reports and the supplied guideline. The initial 50-frame review is superseded by this 73-frame validation.

**PASS: 73 pages — one cover, 65 content slides and exactly seven checkpoint title pages.** Every content slide has a source line and the complete seven-mode tracker. All 73 frames have presenter notes. The final frame is titled **Key Takeaways**. No References slide was added.

Final official command:

```bash
python3 /Users/imtk/.codex/skills/report-to-slides/scripts/build_check.py slides/main.tex
```

Exit code **0**: `CLEAN: no overflow, missing glyph, undefined citation/reference, text-heavy frame, or structure problem.`

Final PDF SHA-256: `51386b86ba02d39f5e7e09f16b0174ca61d107fc5cf3da026efe9721a030015f`.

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
