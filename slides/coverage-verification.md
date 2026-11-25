# INTEGRATE redesign — 15 November 2026

Current pages 15–18 follow `plan-pages-15-18.md`: page 15 shows four tool/function columns; page 16 pairs wrong cells, stale charts and incorrect anatomy with checks and a source-to-release flow; page 17 distinguishes patient handout review from scientific figure review, including anatomy, labels, orientation, implants and fabricated details; page 18 shows the explicitly retracted rat figure and two separate 24/24 study-rating endpoints. The rat figure is not part of the musculoskeletal study. All four pages cite public primary sources rather than internal reports. Total remains 78 pages; earlier mappings below are historical.

---

# Current two-page ASK split — 15 November 2026

The deck has 78 pages. Former page 9 is now page 9, Six practical use cases, and page 10, Research findings. Page 9 presents six use cases as icon cards with shortened captions. Page 10 pairs positive findings with cautions: the left panel starts with 228 AI-generated hip-fracture management recommendations and 88.2% excellent advice clarity, followed by 7.9% fabricated citations (explicitly out of 2,556 citations). The right panel starts with 90/100 selected-AAOS-guideline agreement and 78/100 agreement with the physician's plan in 100 orthopedic vignettes, followed by errors integrating patient factors and assessing disease severity and progression. The full descriptions and 1.1% guideline-reference overlap remain in presenter notes. Pages 1–8 retain their content; former pages 10–77 move to 11–78 with unchanged content apart from their automatic page numbers. Tools galleries are now 8, 14, 20, 38, 49 and 58; the model-provenance table is page 66. `build/revised-frame-map.json` records all 78 frames.

Page 11 subsequently replaces the guideline-summary example with the user-supplied seven-part orthopedic journal-club prompt: attached-paper-only critical summary, original numerical results, study-design limits on causal claims, six table fields plus three study limitations, explicit missing/ambiguous-information handling, and verification against Methods, Results or tables. Its callout descriptions follow the supplied wording. The slide title is "A structured prompt makes AI outputs easier to inspect"; the bold journal-club example heading appears above, outside the prompt box. Left and right component boxes have equal widths and top-aligned icons, with slimmer reminder boxes at the far right.

The records below describe earlier revisions and retain their historical page numbers.

---

# Current ASK and tools revision — 15 November 2026

The revised sequence has 77 pages. Former ASK pages 8–13 are consolidated into three content slides on pages 9–11, following a new ASK tools gallery on page 8. Six dedicated tools pages follow the six functional checkpoint dividers: ASK 8, INTEGRATE 13, RESEARCH 19, AUTOMATE 37, PROTOTYPE 48 and DEVELOP 57. Responsible AI remains the shared safety rail. The opening pages 1–7 and all later original frames retain their content; later numbers change only for insertions and consolidation.

| Current pages | Previous 74-page deck | Treatment |
|---|---|---|
| 1–7 | 1–7 | Preserved |
| 8 | Added | ASK names and logos |
| 9–11 | 8–13 | Six use cases and two separately labelled studies; seven-component source-bounded prompt; six-stage chain and two human gates |
| 12; 14–17 | 14–18 | INTEGRATE divider and content preserved; tools added at 13 |
| 18; 20–35 | 19–35 | RESEARCH divider and content preserved; tools added at 19 |
| 36; 38–46 | 36–45 | AUTOMATE divider and content preserved; tools added at 37 |
| 47; 49–55 | 46–53 | PROTOTYPE divider and content preserved; tools added at 48 |
| 56; 58–68 | 54–65 | DEVELOP divider and content preserved; tools added at 57 |
| 69–77 | 66–74 | Responsible AI and closing preserved |

The ASK revision follows `01-ask/report/main.pdf`, especially physical PDF pages 6–7, 12–19 and 26–27. Dagher's 90/100 guideline and 78/100 attending-plan agreement remain distinct from McCavitt's citation endpoints (2,556 citations, 7.9% fabricated, 1.1% guideline-reference overlap). The prompt separates task and audience as a seven-component teaching adaptation of the report's six-field framework. The chain retains the proposed-workflow boundary and independent source checks. Independent-first resident reasoning is retained in notes rather than a standalone slide; citation verification recurs across the three ASK slides and the preserved Responsible AI material. The older tables below are historical coverage records and do not describe current page numbers. `build/revised-frame-map.json` gives the current full sequence.

---

# Historical opening-page revision — 14 November 2026

The current deck has 74 pages. Page 4 is neutral. Former pages 5–7 were replaced with the output/consequence diagram on page 5 and the Level/Tools plus Responsible AI tables on page 6; both are neutral. The original audience questions remain on pages 2–3. Former pages 8–75 are unchanged and now appear as pages 7–74. Subtract one from those page references in the historical coverage map below. The artifact and human-check overview and the additional audience poll were removed at the user's request; detailed teaching content remains in the corresponding level sections. Page 6 subsequently adopted the existing booktabs theme, added Hermes Agent, removed Scopus, and incorporated the supplied logo references. Page 5 no longer displays the four numbered risk factors. See `build/revised-frame-map.json` for the current sequence.

---

# Final coverage verification

Reviewed 13 November 2026 against `presentation.md`, the headings and topic lists in `AI in Orthopedics.docx`, the seven research reports, and the final 75-frame `main.tex`. DOCX text was read directly from `word/document.xml`; heading names below avoid ambiguous XML paragraph numbers.

**Result: all 42 planned teaching topics and every major DOCX topic group are represented in the final deck.** The initial 50-frame deck was expanded by 23 content frames. Two user-requested audience-question slides were then inserted as pages 2–3. The final deck contains one cover, 67 content slides and exactly seven checkpoint title pages. The 6 + 1 sequence is preserved; RESEARCH has 16 content slides and AUTOMATE nine. The table below maps audience-visible substance; supporting nuance and empirical limitations also remain in presenter notes. Coverage means the learning point is present, rather than every sentence or optional link being reproduced verbatim.

Current frame numbers supersede the 50-frame mapping in `coverage-audit.md` and the historical initial outline table. Current frame titles are in `build/revised-frame-map.json`.

Pages 2–3 contain the user-supplied Thai audience question and six discussion prompts, with no active checkpoint. The plan mapping below includes their two-page offset.

## All 42 plan pages

| Plan page / teaching topic | Final slides | Audience-visible verification |
|---|---|---|
| 01 — Task and risk determine the AI mode | 4, 7 | Six modes with safety rail; intended artifact, check and consequence; wording/evidence/tool/model examples |
| 02 — Work modes rather than maturity ranking; audience poll | 5–6 | Six artifacts and human checks; explicit audience poll for all six modes |
| 03 — Output and consequence before tool choice | 7, 42 | Wording, evidence and prototype/model examples; action-specific permissions |
| 04 — Bounded conversational uses | 9–10 | ChatGPT/Gemini/Claude; journal club, conference, patient draft, quiz, abstract edit, guideline, checklist and expert-discussion menu; vignette results qualified |
| 05 — Reusable prompt and its limit | 11, 14 | Copyable source-bounded prompt, task/audience, constraints, output/uncertainty; original-source support check; fuller prompt-performance limitations in notes |
| 06 — Staged question and independent reasoning | 12–13 | Define/extract/compare/critique/verify/human conclusion; independent initial answer, challenge and retained human explanation |
| 07 — Citation identity versus support | 14 | Identity, exact claim support, supported/uncertain/unsupported resolution |
| 08 — AI inside productivity software remains a draft | 16–18 | Docs/Word, Sheets/Excel, Slides/Canva; source→artifact→release; independent arithmetic, denominator and updated-chart checks |
| 09 — Patient visuals versus scientific figures | 17, 19 | Approved timeline, patient infographic, approach visual, poster and conference deck; anatomy/orientation/implant/label checks; image-study result bounded |
| 10 — Traceable research chain | 21, 25–36 | Question/search, evidence/analysis and manuscript/release records, elaborated in the following practical frames |
| 11 — Specify a meaningful research question | 22 | Synthetic 12-month TKA PICOTS; STORM viewpoints/omitted terms; clinicians refine and approve |
| 12 — Discovery versus reproducible retrieval | 23–24 | PubMed/Scopus strategy; Consensus candidates; ResearchRabbit citation/author/collaborator route; Connected Papers seed landscape; original verification |
| 13 — Reproducible search record | 25 | Platform/date/version, exact strategy, export, changes and verified citation-search seeds |
| 14 — Study-level literature matrix | 26–27 | Synthetic S1–S3 audit including deliberate 31/30 error; complete identity/design/PICOTS/result/bias/relevance/locator/status schema; linked reports and “not reported” rule |
| 15 — Provisional gap after retrieval and appraisal | 28–29 | Retrieval/linked-report audit, bias/precision/relevance, population/method/outcome/follow-up comparison and underrepresentation |
| 16 — Design and analysis before generated code | 30 | Eligibility/time zero, estimand/outcomes, dictionary/missingness, confounders, raw-to-table trace and independent statistical review |
| 17 — Manuscript claim audit and human resolution | 31–33 | Number/denominator/causal/citation checks; linked source/claim notes; reviewer questions; human draft→AI audit→manual resolution→mentor review |
| 18 — Journal selection and AI disclosure | 34–35 | Elsevier Journal Finder as shortlist; scope/type/indexing/fees/timing/current guide; disclosure record; dated JBJS editorial versus unverified current article policy and separate OrthoBuzz scope |
| 19 — Verifiable research packet | 36 | Eight explicit artifacts: question, strategies/exports, screened studies, source-linked matrix, gap statement, design/analysis plan, claim ledger, journal checklist; reviewer/unresolved status |
| 20 — Agent versus chatbot/fixed workflow | 38 | Goal/plan/subtasks, conditional tools, observation/progress and stop/retry; actual side effects |
| 21 — Bounded first agent task | 39 | Approved public-paper set, read-only folder, draft matrix/questions, clinician field check; Claude Cowork access/data-mode/write boundary |
| 22 — Field-level provenance | 40 | Identity/locator, extracted value/status, uncertainty, correction and approval |
| 23 — Action-specific approval | 41–42 | Exact-change approve/reject/verify loop; read, draft, modify, send/publish and clinical-action classes; file-edit approval does not authorize transmission |
| 24 — Retrieved content cannot grant authority | 43, 45 | Trusted policy versus retrieved text; restricted tool scope; injected-instruction acceptance case |
| 25 — Harness versus governance | 44 | Runtime controls versus purpose/owner/approval/validation/monitoring; source→permission→approval→action→outcome→owner record; sensitive-log caveat in notes |
| 26 — Failure, rejection and recovery | 45 | Synthetic missing/conflicting source, misleading citation, injected instruction, unauthorized effect and reject/recover fixtures; no pass rate claimed |
| 27 — Choose autonomy only when needed | 46 | Prompt/fixed-workflow/conditional-agent selector; smallest tool set, draft endpoint and permission expansion after testing |
| 28 — Prototype as an independent-test loop | 48–50 | Describe/generate/test/refine; named tool surfaces; broad orthopedic candidate menu and exact source/action boundaries |
| 29 — Formula correctness versus clinical tool validity | 51–52 | Versioned PROMIS lookup fixture; normal/boundary/missing/invalid/unit/version/security/usability/error checks; independent synthetic date test |
| 30 — Prototype-to-product handoff | 53–54 | Implementation/usability/security/clinical gates; clinician, engineer/IT, institutional and maintenance owners; use/source/version/data flow/tests/known failure/monitoring/recovery |
| 31 — Clinical task before model brand | 56–57, 65 | Intended patient/user/time/action/comparator; fracture/OA/segmentation/landmark/alignment/implant/planning/motion/monitoring menu; meaningful labels and surgeon role |
| 32 — Measurement agreement versus rehabilitation benefit | 57–58 | Gait/posture/ROM and monitoring channels; sensor→estimate→agreement→clinical outcome; device/reference/no-output and separate benefit claim |
| 33 — Data, reference labels and patient partition | 59, 65 | One patient partition; locked test; views/sites/devices/age/severity/implants coverage; label rules, disagreement and adjudication; no-output/exclusion record |
| 34 — Evaluation beyond aggregate accuracy | 57, 60–61 | Synthetic prevalence/PPV arithmetic; task-specific overlap/degree/error checks; sensitivity/specificity/PPV/NPV, calibration, subgroups, no-output, external shift and monitoring |
| 35 — Human-plus-AI clinical evaluation | 62 | Model alone/human alone/human+AI comparator; distinct reader-study AUC and speed endpoints; no patient outcomes tested; errors/workload/harms |
| 36 — Exact medical-model provenance and multimodal limits | 63–65 | Exact MedGemma/SAM-family/ThaiLLM identities and uncertainty; imaging/notes/labs/PROMs/gait/video/wearables; later PROM/readmission cannot be predictor input; clinical reference remains human-defined |
| 37 — Privacy before tool input | 68–69 | Actual data flow; HN/AN/national ID/birth date, notes/images/overlays/DICOM/metadata/context; synthetic demonstration and assessed lower-data alternatives |
| 38 — Verify exact claim against original | 70, 14 | Original source, population/outcome/wording/strength, uncertainty and independent review; self-checking is not independent source review |
| 39 — Authority to reject or stop | 71, 13 | Independent initial view, AI comparison, evidence verification and decide/reject/stop; named authority and escalation |
| 40 — Separate clinical/research/publication/deployment duties | 72–73 | Responsibility matrix; Thai PDPA/subordinate rules, protocol/consent/ethics, hospital rules and vendor terms; performance does not replace authorization |
| 41 — Five safety checks across all modes | 74, 4 | Privacy, evidence, verification, oversight and accountability; teaching-framework status retained in presenter notes |
| 42 — Right capability, evidence and human release decision | 75 | Task/artifact, necessary capability, named evidence/check/reviewer and draft/defer when evidence or authority is missing |

## Original DOCX heading and topic groups

| DOCX heading / topic group | Final slides | Treatment and boundary |
|---|---|---|
| Main practical orthopedic focus; six levels; “Where Are You on the AI Ladder?” | 1–5; checkpoints 6, 13, 18, 35, 45, 53, 65 | 6 + 1 journey and audience poll; modes selected for a task rather than a requirement to reach Level 6 |
| ASK — named tools and immediate practical use cases | 7–9 | All named chat tools and the complete major use menu, including concepts, guidelines/comparisons, checklist, abstract, patient draft, resident quiz and biostatistician preparation; proposed drafts |
| Prompt chaining; “Think First, Then Ask AI”; AI is not a source | 10–12, 68–69 | Independent reasoning, staged work, challenge, original evidence and human decision; no validated teaching-effect claim |
| INTEGRATE — Docs/Workspace, Sheets/Excel, Slides/Canva | 14–16 | Tool/category-to-artifact checks, denominator arithmetic and chart/export inspection |
| Patient infographic, rehabilitation timeline, surgical approach, teaching poster, conference presentation | 15, 17 | All five are visible; approved content, intervals, anatomy, labels, viewing size, results and permissions |
| Scientific Figure is not a decorative image | 17 | Anatomy/orientation/labels/implants and evidence-qualified musculoskeletal-image study; the optional retraction-news anecdote is not reproduced |
| RESEARCH — clinical problem through question/search/gap/design/collection/analysis/manuscript/submission | 19–34 | Full practical chain; human decisions, records and release artifacts |
| STORM; Consensus; ResearchRabbit; Connected Papers; PubMed/Scopus | 20–23 | Distinct roles visible; no novelty verdict from STORM, no unverified Connected Papers algorithm, no discovery graph substituted for a saved strategy |
| Research Gap; Gemini Notebook; selected-source literature matrix; absent outcomes/follow-up/populations | 24–27 | Synthetic audit plus full extraction schema, locator/status and gap comparison; no clinical result inferred from invented rows |
| Data Collection / Obsidian | 28, 30, 34 | Dictionary/missingness and linked study/source/claim records; Obsidian is not presented as a validated hospital patient-data system |
| Manuscript drafting, auditing, mentor review; Stanford Agentic Reviewer | 29–31 | Author workflow, exact review questions and manual resolution; source evaluation in AI-conference manuscripts is not orthopedic validation |
| Submission; Elsevier Journal Finder; AI policy / JBJS | 32–33 | Visible shortlist checks and dated policy record; unverified current JBJS full policy explicitly marked; no acceptance probability or current fee invented |
| AUTOMATE — goal/plan/subtasks/tools/files/actions/progress/approval; Claude Cowork; human-in-the-loop | 36–40 | All core steps visible across definition, bounded paper-packet workflow and action gates; no deployed hospital-agent claim |
| Risk Gradient; Harness versus Governance | 39–44 | Action-specific boundaries, runtime enforcement, institutional authority, trace, failure/recovery and minimal autonomy; context dependent rather than universal numeric risk levels |
| PROTOTYPE / Vibe Coding — Claude Code, Colab, AI Studio, Lovable; Describe→Generate→Test→Refine | 46–47 | All four tools and their inspectable output surfaces; independent expected behavior |
| Practical Orthopedic Prototypes — calculator/sepsis screen/checklist/countdown/scheduler/PROM/risk/quiz/CRF/dashboard/SOP/journal club | 46, 48–50 | Major candidate menu is visible, including sepsis screening as a bounded candidate requiring an exact validated rule; no score, threshold, real booking or tested application is supplied |
| Prototype is not a clinical product; logic/formula/edges/security/usability/validity/errors; IT/engineers | 49–52 | Independent fixture and acceptance matrix, separate clinical handoff, engineer/IT/institutional/maintenance owners |
| DEVELOP — orthopedic task list; when to build; data/annotation/ground truth/validation; surgeon role | 54–57, 63 | All major task families; meaningful output/reference; choose build/evaluate existing/defer; no untested local model claimed |
| Critical reading beyond Accuracy | 58–60 | Error counts, predictive values, calibration, subgroups, external validation/shift, missing outputs, workflow and human-plus-AI |
| Multimodal Orthopedic AI; MedGemma; MedSAM2/3; ThaiLLM; imaging/notes/labs/PROMs/gait/video/wearables | 61–62 | All model names and channel groups visible; distinct identities, uncertain release/version status and frozen decision time |
| Success Example — Siriraj chest X-ray AI | 64 | Topic retained as an explicitly non-orthopedic institutional service comparison using the primary source recorded in `siriraj-source.md`; 610-site, NHSO and certification assertions are not promoted to confirmed facts |
| Privacy Before Prompt — identifiers, notes, medical images/metadata; safer inputs | 66–67 | Specific identifiers and overlays/DICOM/context; genuinely synthetic cases or assessed lower-data alternatives; name removal alone does not establish anonymity |
| Evidence Before Answer; Accountability Does Not Transfer; Automation Bias | 68–70, 11–12 | Exact original evidence, independent view, reject/stop authority and distinct human clinical/research/publication duties |
| Respect PDPA + Ethics | 71 | Thai PDPA/subordinate rules, protocol/consent/ethics, hospital policy and actual operating permission |
| Conclusion — appropriate level and right problem | 72–73 | All five safety checks, intended artifact, necessary capability, named reviewer and draft/defer boundary |

## Remaining evidence limits, rather than omitted teaching topics

- **Siriraj:** the institutional comparison is included. Current 610-hospital coverage, NHSO authorization, exact registration/certification and patient-outcome gains were not established by the inspected primary source. They remain unasserted. See `siriraj-source.md` and slide 64 notes.
- **Current policy/product/law:** existing report verification dates are retained. This QA pass checks source fidelity and presentation coverage; it does not newly verify every live tool feature, journal rule or local authorization. JBJS's full current article policy remains explicitly unverified in slide 33. Connected Papers mechanism, MedSAM3 release/clinical status and Medical ThaiLLM identity retain source uncertainty.
- **Clinical/prototype candidates:** sepsis screening and other calculators require an exact authoritative rule before implementation. No clinical threshold, recommendation, live app, actual booking, model deployment or application pass rate is asserted.
- **Examples:** study-matrix rows, prevalence arithmetic, scheduling dates and proposed acceptance cases stay synthetic. Published study outcomes retain their model, task, sample and endpoint limits. Reader studies and image rubrics are not patient-benefit evidence.
- **Scope of inclusion:** all 42 plan topics and DOCX major teaching groups are included. Optional social-media/video links, the decorative-image retraction anecdote and unsourced numerical/approval claims are not copied as new evidence. Detailed secondary research tables and workflow variants remain condensed or unused as recorded in the outline; this is not a silent removal of a requested topic.

## Rendering verification

Official `build_check.py` exited **0** for the final 73-page deck. All 13 final contact sheets were visually reviewed, and questionable/new dense slides were opened individually. All 65 content frames have source lines; all 73 have notes. All non-cover pages retain the complete seven-mode tracker, confirmed in the rendered PDF text as well as visual review. No slides were cropped into images, no report-PDF screenshots were used, and no final QA page split was necessary. See `VALIDATION.md` for the final build hash and per-page corrections.


## RESEARCH pages 21–36 revision — 25 November 2026

The user-supplied revised plan replaces current PDF pages 21–36 one-for-one. The deck remains 78 pages, with the RESEARCH tools gallery on page 20 and AUTOMATE beginning on page 37. Revised assets are editable page fragments in `assets/figures/research/`, reusing the existing palette, local tool logos and journey footer. A six-stage research tracker appears on these pages; its active stages are QUESTION, SEARCH and STUDY EVIDENCE.

| Current PDF pages | Revised coverage |
|---|---|
| 21 | Six stages and research-artifact traceability |
| 22–23 | Nine-tool comparison: features, use and limitations |
| 24–27 | Clinical uncertainty, FINER, PICOTS and STORM with evaluation limits |
| 28–32 | Database and supplementary searching, PubMed draft, Consensus, citation networks and search records |
| 33–36 | Underlying-study linkage, extraction schema, Gemini Notebook workflow, extraction studies and provisional gaps |

The worked TKA question targets patient-reported function at 12 months. Page 36 deliberately retains a synthetic 3-month study as indirect evidence and the impossible 31/30 numerator as a red extraction warning. Public interface images illustrate tool entry points; no worked query or extraction was executed. Provenance: `assets/figures/research/IMAGE-SOURCES.md`. The approved plan and final checks are in `build/research-pages-21-36/`.

This revision implements only requested pages 21–36 of the supplied 21–45 plan; it does not insert the plan’s subsequent design, manuscript or submission pages. Original main-source comments and all source frames outside 21–36 are preserved.


## RESEARCH continuation — nine pages inserted on 25 November 2026

The approved plan’s pages 37–45 are inserted after the revised page 36. All 78 existing frames are retained. The deck now has 87 pages, with the original page 37 AUTOMATE divider moving to page 46. Research pages 21–45 now cover the full six-stage plan.

| Current PDF pages | Added coverage |
|---|---|
| 37–39 | Study design, estimand, data dictionary, synthetic code checks, Obsidian and Gemini Notebook |
| 40–42 | Claim ledger, confidence intervals, citation accuracy, AI manuscript critique and its evidence limits |
| 43–44 | Journal verification and AI-use documentation |
| 45 | Verifiable research artifacts, traceability, verification and human accountability |

The new frames reuse the existing research components, fonts, navigation, colors and logos. Editable fragments are `assets/figures/research/page-37.tex` through `page-45.tex`. Public tool entry screenshots are instructional illustrations, with provenance in `assets/figures/research/IMAGE-SOURCES.md`. The source plan is `plan-pages-37-45.md`. No journal match, manuscript upload, AI review or analysis experiment was performed.

Tools-gallery positions are now ASK 8, INTEGRATE 14, RESEARCH 20, AUTOMATE 47, PROTOTYPE 58 and DEVELOP 67. The original page mapping, preservation checks and review notes are in `build/research-pages-37-45/`.
