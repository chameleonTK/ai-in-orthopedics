# Coverage audit before content expansion

Audit scope: `presentation.md` (all 42 planned pages), the original `AI in Orthopedics.docx` (paragraphs extracted from `word/document.xml` with Python stdlib), and the then-current 50-frame `slides/main.tex`. Frame numbers below are this pre-expansion snapshot, including cover and seven dividers; they will shift after insertions. This is a content audit, not a rendered-page/layout approval. All recommendations draw from the seven existing research reports unless explicitly marked as an external evidence gap.

The six-level structure, the emphasis on RESEARCH/AUTOMATE, and the five-check safety rail are aligned. All 42 plan pages have corresponding frames, but correspondence does not establish visible coverage. Practical task menus and decision examples are often compressed into speaker notes; several named tools appear without enough audience-visible explanation of their role. Level 3 has 10 content frames, Level 4 eight, versus four ASK, two INTEGRATE, three PROTOTYPE, six DEVELOP and six Responsible AI frames. Preserve the greater practical depth of Levels 3 and 4 when expanding.

## Plan-to-frame mapping

“Covered” means the main learning point appears on the audience slide. “Thin” means a material planned detail is absent, generalized or relegated to notes. This is not a requirement to reproduce every sentence of the plan.

| Plan | Current frame / title | Coverage and concrete gap |
|---|---|---|
| 01 | 2 — Choose AI from the task and its risk | Covered: staircase/safety rail and task/check/consequence rule. |
| 02 | 3 — Six work modes, six reviewable artifacts | Thin: all six modes/artifacts/checks visible; planned audience poll absent. |
| 03 | 4 — Start with the output and consequence | Covered: wording/evidence/tool/model examples and escalating review. |
| 04 | 6 — Use conversational AI for bounded drafts | Thin: journal club, case conference, patient explanation visible; resident quiz and abstract edit are not part of the visible practical menu. DOCX additionally asks concepts, guidelines, comparisons, checklist and biostatistician preparation. |
| 05 | 7 — Make a prompt easy to inspect | Covered: usable source-bounded prompt and “not stated”; explicit review question and limitation mostly notes. |
| 06 | 8 — Stage the question and keep intermediate work | Covered: full chain plus independent initial answer. Full teaching challenge/review sequence expanded later at plan39. |
| 07 | 9 — A real citation may still fail the claim | Covered: identity/support/resolution and original source check. |
| 08 | 11 — Inspect the finished file before release | Thin: named software visible but broad categories replace task examples. Wrong denominator/cell selection and broken chart update behavior need one concrete example. |
| 09 | 12 — Check patient visuals and scientific figures | Covered: approved rehab instruction, anatomy/labels/implants, study denominator and outcome distinction. Specific practical handout/timeline/poster workflow can be stronger. |
| 10 | 14 — Research quality needs a traceable decision chain | Covered at overview level; broader clinical problem-to-submission sequence compressed into three groups. |
| 11 | 15 — Specify the question before searching | Covered: synthetic TKA PICOTS and AI/human decision boundary. |
| 12 | 16 — Discover candidates; save reproducible retrieval | Thin: all named search/discovery tools visible; ResearchRabbit author/community/collaborator route and seed-landscape contrast need explanation. Connected Papers current mechanism is unverified in source report; do not invent features. |
| 13 | 17 — Save a search record another researcher can rerun | Covered: exact strategy, date/version, export and iteration; no worked actual search string, but schema is usable. |
| 14 | 18 — Compare studies, with source-linked cells | Thin: useful synthetic findings/errors shown; full extraction schema, page/table locators, linked companion reports, and “not reported” rule not visible. The title promises source-linked cells that the displayed exercise does not show. |
| 15 | 19 — Treat a research gap as provisional | Thin: retrieval, bias, precision and relevance visible; population/outcome/follow-up gap map and underrepresented groups remain abstract/notes. |
| 16 | 20 — Set the design before AI writes analysis code | Covered: time zero, estimand, dictionary, missingness, confounders, raw-to-table and independent review. |
| 17 | 21 — Reconcile claims before submission | Mostly covered: reconciliation and author resolution visible. Stanford Agentic Reviewer and Obsidian appear as a short footer-like takeaway; their role, limitations and approved-data boundary need a practical source-note example. |
| 18 | 22 — Check the journal guide and AI disclosure | Mostly covered: shortlist, author guide, disclosure fields and human authorship. Named JBJS policy uncertainty and dated record deserve visible treatment for DOCX alignment. |
| 19 | 23 — Finish with a verifiable research packet | Thin: current “all six records” differs from plan’s eight artifacts. Screened-study list and explicit gap statement absent visibly; retain the eight-artifact packet and reviewers/unresolved fields. |
| 20 | 25 — An agent chooses the next action | Covered: chatbot/fixed workflow/agent control flow and side effects. |
| 21 | 26 — Begin with a bounded evidence packet | Covered: approved public paper set, read-only folder, draft-only writes, clinician check and Cowork boundary. |
| 22 | 27 — Make every extracted field reviewable | Covered: identity/locator, uncertainty statuses and reviewer resolution. |
| 23 | 28 — Pause before a consequential action | Thin: exact-change approval loop visible, but requested read→draft→modify→transmit/publish→clinical action gradient relegated to notes. Make action classes and separate send approval visible. |
| 24 | 29 — A retrieved paper cannot grant tool authority | Covered: trust boundary, malicious instructions and restricted scope. |
| 25 | 30 — The harness enforces; governance decides | Covered: runtime vs institutional roles and trace chain. Sensitive logs caveat in notes only. |
| 26 | 31 — Test failure, rejection and recovery | Covered: source uncertainty, injection, unauthorized effect and recovery; synthetic status explicit. Misleading real citation can be an additional test detail without another frame. |
| 27 | 32 — Use autonomy only where the task needs it | Covered: prompt/fixed workflow/conditional agent selector and earned permission. |
| 28 | 34 — A prototype makes assumptions testable | Covered core loop; practical menu is brief and named tools are a header without role distinction. DOCX candidate menu broader. |
| 29 | 35 — A correct formula can be the wrong clinical tool | Thin: exact PF manual/lookup/missing case and intended-use distinction visible; normal/boundary/invalid/unit/version/permission checks need fuller acceptance matrix. |
| 30 | 36 — Clinical use needs a new handoff decision | Thin: stage gates visible; concrete handoff artifacts, named IT/engineer roles and maintenance/known-failure record mostly notes. |
| 31 | 38 — Begin with the clinical decision | Thin: intended use is clear but practical orthopedic task menu entirely notes-only. Display examples with output and specific human check. |
| 32 | 39 — Measurement agreement is not rehabilitation benefit | Covered conceptual distinction; gait/posture/ROM/wearable/video channels and actual clinical response pathway need a visible orthopedic anchor. |
| 33 | 40 — Keep related images in one patient partition | Covered partition principle; annotation/adjudication and representation across views/hardware/age/rare cases less visible than planned. |
| 34 | 41 — Show the errors behind aggregate accuracy | Thin: strong synthetic prevalence/PPV arithmetic, but calibration, subgroup failure, no-output rate, task-matched measurement metrics, external shift and monitoring are notes-only. |
| 35 | 42 — Evaluate clinicians using the AI | Mostly covered: distinct studies/endpoints and workload/harms visible; comparison of model alone/human alone/human+AI and evidence-stage ladder could be explicit. |
| 36 | 43 — Identify medical models by exact provenance | Covered cautious named-model table. Multimodal channel list and decision-time leakage task absent visibly and deserve a separate short frame. Preserve ThaiLLM ambiguity, distinct SAM projects and unverified release caveat. |
| 37 | 45 — Review privacy before data reaches the tool | Thin: data-flow gate visible but HN/AN/IDs, notes, overlays/DICOM examples and alternatives largely notes-only. |
| 38 | 46 — Verify the exact claim against the original | Covered: original source, exact claim, uncertainty and independent check. |
| 39 | 47 — Give the reviewer authority to reject or stop | Covered: independent initial view, evidence and stop/override authority. |
| 40 | 48 — Keep clinical and institutional approvals distinct | Covered accountability matrix; Thai PDPA, informed consent and ethics source scope in notes/source lines rather than plain visible body. |
| 41 | 49 — Strengthen five checks as consequences rise | Covered all five questions; no repeated staircase but conceptual rail intact. Teaching-framework status in notes only. |
| 42 | 50 — Key Takeaways | Covered right-level choice, named evidence/check/reviewer and defer/draft boundary. |

## Original DOCX alignment

Paragraph numbers refer to nonempty/empty paragraph positions in the original XML, not Word page numbers.

| DOCX requirement | Current audience-visible coverage | Audit judgment |
|---|---|---|
| Practical orthopedic focus; six levels; Levels 3/4 FOCUS and others SKIM (5–51) | All levels; greater Research/Automate depth | Aligned structure. Add examples within the existing emphasis; avoid expanding generic safety lecture at the expense of practical research/agent work. |
| Audience poll and task→level map (79–97) | Map present; poll only notes | Add short audience prompt with recognizable tasks. |
| Named chat tools and immediate task menu (101–114) | Three tools named, three examples | Add source-bounded guideline/abstract/quiz/checklist/biostatistician examples; no claim these replace clinical judgment. |
| Prompt chaining, resident reasoning, AI≠source (115–134) | Explicit chain and source audit | Aligned. Preserve proposed-teaching status. |
| Docs/Sheets/Slides/Canva + patient education/timeline/approach/poster/conference (139–149) | Tool names, artifact checks; few worked uses | Thin practical treatment. Display task→draft→specific verification. |
| Scientific figure≠decoration; anatomy/label/orientation/implant failures (150–161) | Explicit and evidence-qualified | Aligned. The linked retraction anecdote is optional; not a missing teaching concept. |
| Clinical problem→question→search→gap→design→collection→analysis→manuscript→submission (167–182) | All phases represented | Aligned broadly; one study-design frame is appropriate for talk scope. |
| STORM, Consensus, ResearchRabbit, Connected Papers, PubMed/Scopus (183–203) | Named in table; limited role explanation | Add research-community vs seed-landscape distinction with verification caveat. No need to reproduce vendor algorithms. |
| Selected-source literature matrix with schema, gaps, absent outcomes/follow-up/populations (204–224) | Synthetic study table and generic gap loop | Add visible extraction schema/locator/status plus bounded gap example. Core missing practical content. |
| Obsidian as proposed data-collection item (225–228) | Named only in takeaway/notes | Correct source-aware treatment is linked literature notes, not validated patient-data capture. Display a linked note/source/claim record and explain approved system boundary. |
| Manuscript workflow and Stanford Agentic Reviewer (229–238) | Audit and human resolution visible | Mostly aligned; show reviewer suggestions as questions. Its source evaluation was AI conference papers, not orthopedic validation. |
| Elsevier Journal Finder + scope/type/APC/indexing/timing + journal AI policy/JBJS (239–251) | Shortlist/checks/disclosure present; JBJS not visible | Add current author-guide check and dated policy record. Acceptance probability/timing should not be inferred from finder ranking. |
| Goal→plan→subtasks→tools/files/actions→progress→approval; Cowork/HITL (256–281) | Definition + bounded journal-club packet + gates + harness/governance | Aligned practical emphasis; display the explicit action gradient, retaining context dependence of risk. |
| Vibe-coding tools, loop and broad prototype candidates (284–306) | Names/loop; five candidates | Thin candidate/menu treatment. Add scheduler/CRF/dashboard/checklist/quiz or SOP assistant as proposed exercises; exact source rule and action boundary matter more than exhaustive tool list. |
| Prototype≠clinical product; logic/formula/edges/security/usability/validity/error handling; IT/engineers (307–318) | Formula example and generic stage gates | Add acceptance matrix and concrete handoff owner/artifacts. |
| Orthopedic clinical task menu, build when data/labels/validation, surgeon role, critical reading (321–355) | Intent/split/PPV/human-AI visible, task list in notes | Add task/output/check menu, metric types, external shift and surgeon-led build/evaluate/defer gate. |
| Multimodal imaging, notes, labs, PROMs, gait/video, wearables (357–368) | Only model table and note mentioning leakage | Missing visibly. Reuse report’s decision-time illustration with permitted pre-decision vs future outcomes. |
| Chest-X-ray Siriraj/NHSO 610-site “success”/certification story (369–373) | Omitted | Evidence gap, not an omission to copy uncritically. Original source is secondary news; seven reports do not verify all deployment/approval/certification assertions. A newly verified official program description can support a narrow non-orthopedic implementation comparison, with exact supported scope only. Do not silently carry over 610/NHSO or broad outcome benefit claims. |
| Specific patient identifiers/images/metadata; safe alternatives (379–392) | Synthetic-case rule and abstract flow; details notes-only | Add concrete identifiers, DICOM/overlay examples and safe demo inputs. Avoid claiming a name removal or aggregate label proves anonymity. |
| Evidence/oversight/accountability/PDPA/ethics (393–412) | Explicit rail/accountability, PDPA mostly notes/source line | Add plain visible Thai PDPA/institutional review wording tied to actual flow, not a universal legal authorization. |
| Right problem/right level and when to defer (414–424) | Opening and closing | Aligned. |

## Prioritized source-supported insertions

1. **Research matrix → provisional gap → eight-artifact packet.** Expand plan14/15/19 without replacing the existing useful synthetic error table. Show study identity/design/PICOTS/outcome/follow-up/effect/uncertainty/bias/locator/status, one row per study with linked reports, “not reported” rather than inferred values, and the missing screened-study list/gap statement. Grounding: `03-research/report/_p1.tex`, sections “Evidence synthesis and research gaps,” “From a matrix to a provisional gap,” and “Gemini Notebook and extraction error” (around190–239); `03-research/report/_p2.tex`, repeatable TKA exercise and summary. These are teaching workflows, not validated clinical interventions.

2. **Named research tools as workflow roles.** Expand plan12/17/18: database strategy vs discovery, linked Obsidian note record, reviewer question→source→human resolution, journal shortlist→live author instructions. Grounding: `03-research/report/_p1.tex:146–148,235–239`; `_p2.tex:73,141,185,216–244`. Connected Papers’ current graph construction was unverified; Stanford reviewer evidence does not validate orthopedic manuscripts; JBJS2023 editorial is not verified current policy.

3. **Agent action classes and exact approval.** Add visible read/draft/modify/transmit/publish/clinical-action map adjacent to plan23; show exact diff/destination and separately approved transmission. Grounding: `04-automate/report/_p2.tex:30–51,82–105,147–167`. This is a context-dependent teaching gradient, not absolute low/medium/high risk or a hospital policy.

4. **Clinical task and metric menu plus surgeon’s build/evaluate/defer role.** Adjacent to plan31/34, use fracture→detection errors, OA→per-grade errors, segmentation→mask checks, alignment→degree error/no-output, implant→catalog coverage; give research-build vs existing-tool/local-test vs defer branches. Grounding: `06-develop/report/_p1.tex:1–77`; `_p2.tex:72–124`; `_p3.tex:126–163`, including existing `fig:build-decision`. Keep numerical results tied to original study setting; menu is not product recommendation.

5. **Multimodal decision-time example.** Add after plan36 or before it. Show imaging/notes/labs/PROMs/gait/video/wearables and the frozen decision time; later PROM/readmission cannot become predictor input. Grounding: `06-develop/report/_p3.tex:65–87`, existing `fig:multimodal-time`. A synthetic example, not evidence of a working local recovery model.

6. **Prototype acceptance and handoff.** Extend plan28–30 with candidate artifact→exact rule→independent fixture→failure/stop action, then clinician/IT/engineer/governance handoff. Include boundaries/missing/invalid/mixed units/source-version tests and usability/security/clinical-validity distinctions. Grounding: `05-prototype/report/_p1.tex:43–105,200–250`; `_p2.tex:1–76,99–184`. Avoid unnamed “sepsis score” implementation or live booking demo without a specified validated instrument/action rule.

7. **Practical ASK/INTEGRATE examples and concrete privacy.** Prefer one concise example/menu per skim level. Grounding: `01-ask/report/_p1.tex` practical-use and acceptance sections; `02-integrate/report/_p1.tex:38–84`, `_p3.tex` approved-instruction/timeline workflow; `07-responsible-ai/report/_p1.tex:1–30`, `_p2.tex:86–184`. Source-bound patient material, formula denominator and chart update checks, HN/AN/IDs/DICOM/overlays and local data flow directly serve the audience.

## Evidence boundaries for completion

- Preserve synthetic labels and denominators for the TKA study matrix, prevalence arithmetic and proposed test fixtures. Their values are not clinical evidence.
- Preserve distinct identity/status of MedSAM2, Medical SAM2 and MedSAM3; do not convert an announced release into a verified release. “Medical ThaiLLM” remains version-ambiguous; no orthopedic performance number follows from the source plan.
- Product/report-source verification dates are November2026 snapshots. This audit does not refresh product features, journal instructions or law.
- The manifest currently identifies only `03-research/report/main.tex` as REPORT, although deck content draws from all seven reports. Record the expanded provenance in the outline/audit and preserve per-frame source labels; a successful build of the Level3 report alone is not a claim audit of the entire talk.
- After insertion, update plan→frame numbers/outline, rerun the official build checker, and inspect every freshly rendered page. This audit does not certify layout or visual legibility.
