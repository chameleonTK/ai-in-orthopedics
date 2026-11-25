# Slide outline: Practical AI for Orthopedic Surgeons

Primary report: `/Users/imtk/Desktop/AI in Orthopedics/03-research/report/main.tex`  
Additional sources: all six companion reports in `01-ask`, `02-integrate`, `04-automate`, `05-prototype`, `06-develop`, `07-responsible-ai`, including their `_p*.tex` and `refs.bib`.  
Guideline: `/Users/imtk/Desktop/AI in Orthopedics/slide-guideline-latex/main.tex`  
Controlling plan: `/Users/imtk/Desktop/AI in Orthopedics/presentation.md`  
Status: **APPROVED — existing user approval of presentation.md and instruction to create the deck now, with slight changes. No further approval round.**

**Current approved revision (15 November 2026): 78 frames.** Split former page 9 into page 9, Six practical use cases, and page 10, Research findings, using the user's six use cases and study findings. The latest style update uses six icon cards with concise captions on page 9 and a good-finding-then-caution sequence in each page 10 panel: 88.2% clarity followed by 7.9% fabricated citations on the left, and 90/100 AAOS agreement plus 78/100 agreement with the physician's plan followed by patient-factor/severity/progression errors on the right. Full descriptions and additional study endpoints remain in presenter notes. The prior prompt and prompt-chain slides move to pages 11–12. Page 11 now uses the user-supplied seven-part orthopedic journal-club prompt, with its exact instructions and updated callout descriptions. The original slide title is retained; the bold example heading sits above, outside the prompt box. Component boxes have equal widths and top-aligned icons; the three stacked inspectability reminders are slimmer. Tools pages are now 8, 14, 20, 38, 49 and 58; model provenance is page 66. The current full sequence is in `build/revised-frame-map.json`. Earlier tables and revision notes below are historical.

Revision sources: the user's supplied wording and `01-ask/report/main.pdf` with its corresponding TeX/bibliography. No other teaching content is added or removed. Verified total: **77 + 1 = 78**.

**INTEGRATE redesign approved (15 November 2026): pages 15–18.** Implement `plan-pages-15-18.md`: four feature columns, three artifact failure modes, patient-handout/scientific-figure review panels, and the retracted rat-image example alongside the separate Ajmera et al. (2024) study. Keep 78 frames and the page 13/14/19 boundaries. Revised-page citations point only to published papers, public product documentation, professional guidance, and the publisher statement; no internal report is cited. Earlier descriptions of these four frames are historical.

## Production decisions

- **50 frames:** one cover, 42 plan content pages, exactly seven checkpoint divider pages. The final plan page becomes the frame titled exactly **Key Takeaways**, preserving its practical decision card substance.
- Preserve the guideline's existing fonts, palette, cover, seven checkpoint titles and progress tracker. Every content frame shows all seven checkpoint labels and highlights the current checkpoint. The two user-requested audience-question pages (2–3) show the complete journey without an active checkpoint; other intro pages show ASK selected; their prose explains the rail applies throughout.
- Exactly one checkpoint divider before each of ASK, INTEGRATE, RESEARCH, AUTOMATE, PROTOTYPE, DEVELOP and RESPONSIBLE AI. No extra section-divider pages and no References frame.
- Levels RESEARCH and AUTOMATE retain 10 and 8 content pages respectively. Practical artifacts carry the story: prompt, citation audit, search record, evidence matrix, manuscript audit, bounded agent packet, independent fixture, model evaluation and release decision.
- English is the report language. Retain the guideline's Thai cover subtitle if desired; keep report material and source names in English. No invented author, institution, logo, clinical image, patient example, data, demonstration result or new factual claim.
- Each content frame has at most four short bullets per list; split into two columns/cards for the five-part safety rail or use a table. Presenter details belong in notes. Copy source diagrams as editable TikZ with guideline roles; select a readable subset of table rows rather than shrinking dense tables.
- Show one concise source line on every content frame; retrieve exact author/title/year/URL from the relevant report's own `refs.bib`. Qualify duplicate bibliography keys by their report. A report's verified-November-2026 marker remains dated evidence, not a new live verification claim.
- Every example remains clearly synthetic/proposed. Use the source's actual study counts and endpoints only. Do not infer patient benefit from a vignette score, image rubric, reader-study gain or faster reading.
- Source inconsistency to resolve consistently: the research report has a 12-week PICOTS table and a 12-month full running exercise. Use the **12-month** question approved on plan page 11 and in `03-research/report/main.tex`; update only the illustrative timing cell when excerpting `tab:picots`, and do not pool the two teaching examples.

## Branding

| Slot | Value | Taken from |
|---|---|---|
| Cover title | Practical AI for Orthopedic Surgeons | User-approved topic and guideline title |
| Cover subtitle | Six steps + one safety rail | Approved 6 + 1 journey and guideline cover |
| Cover tagline | A practical map from everyday assistance to clinical AI development | Guideline / seven-report scope |
| Thai subtitle | แนวทางการประยุกต์ใช้ปัญญาประดิษฐ์ (AI) สำหรับศัลยแพทย์ออร์โธปิดิกส์ในเชิงปฏิบัติ | Guideline cover |
| Cover footer label | THE 6 + 1 JOURNEY | Guideline |
| Footline left | Numbered checkpoint section | Guideline `\insertsectionhead` |
| Footline right | Frame number; seven-step tracker | Guideline |
| Author / affiliation / logo | Empty; source reports supply none | Reports `\rrsetauthor{}` / `\rrsetorg{}` |
| PDF title / author | Practical AI for Orthopedic Surgeons / empty | Approved title / source metadata |

## Color mapping

| Report color | Report role | Guideline role |
|---|---|---|
| `rrprimary` | Structure, ordinary diagram boxes and arrows | `slprimary` |
| `rraccent` | Emphasis / consequential branch | `slaccent` |
| `rrgray` | Secondary labels / captions | `slmuted` |
| `rrkt` | Human action / takeaway | `sltake` |
| `rrnote` | Secondary information | `slnote` |
| `rrwarn` | Warning / uncertainty | `slwarn` |
| `rrdef` | Definition / distinct category | `slnote` (distinguish with text, not hue alone) |
| `rrcodebg` | Neutral code background | `slcodebg` |
| black / white | Text / background | `slink` / white |

## Guideline layout catalog

Use the existing skeletons: `slcover` for cover; `sldivider` for checkpoint; `.55/.40` columns for bullets + `card`; `.48/.48` for two cards; `.31` columns for three cards; `block` plus bullets; centered editable TikZ; booktabs table; code + expected output only if genuinely needed (none required here); source line through `source` or `sourcetext`; closing bullets titled Key Takeaways. Reuse `smalllabel`, `takeaway`, `card`, `slsetlevel` and `slprogress`. Do not import guideline demonstration text or illustrative chart numbers.

## Slides

The **Plan** column points directly to the detailed objective, content and presenter script in `presentation.md`. Keep its substance; shorten headlines only for legibility. Source locations below are report-qualified labels. All rows are kept; dense secondary evidence is listed later as unused rather than hidden crossed-out slides.

| # | Section / tracker | Frame title | Layout | Illustration / source material | Plan | Keep / Skip |
|---|---|---|---|---|---|---|
| 1 | 00 / Journey | Practical AI for Orthopedic Surgeons | cover | Existing guideline `slcover`: six steps + one safety rail | added cover | keep |
| 2 | 00 / Journey; level 1 | The right AI level depends on the orthopedic task and its risk | figure + takeaway | 07-responsible-ai:fig:safety-rail | 01 | keep |
| 3 | 00 / Journey; level 1 | Six levels describe different kinds of work, not a maturity ranking | table | 07-responsible-ai:tab:level-gates | 02 | keep |
| 4 | 00 / Journey; level 1 | Start with the output and consequence before choosing a tool | two-column cards | 04-automate:fig:risk-gradient | 03 | keep |
| 5 | 01 / ASK; level 1 | ASK | section divider | `sldivider{1}{ASK}`; Create a bounded answer or draft, then check the original source. | checkpoint 1 of 7 | keep |
| 6 | 01 / ASK; level 1 | Conversational AI is useful when the output is bounded and reviewable | table + study callout | 01-ask:tab:taskmap; 01-ask:tab:useevidence | 04 | keep |
| 7 | 01 / ASK; level 1 | A precise prompt makes mistakes easier to find | figure + takeaway | 01-ask:fig:promptanatomy | 05 | keep |
| 8 | 01 / ASK; level 1 | A staged question exposes claims that a one-shot answer can hide | figure + two bullets | 01-ask:fig:chain; 01-ask:fig:residentloop | 06 | keep |
| 9 | 01 / ASK; level 1 | A real citation can still fail to support an AI claim | two-column audit table | 01-ask:fig:citationflow; 01-ask:tab:claimaudit | 07 | keep |
| 10 | 02 / INTEGRATE; level 2 | INTEGRATE | section divider | `sldivider{2}{INTEGRATE}`; Work in familiar files and inspect the final artifact. | checkpoint 2 of 7 | keep |
| 11 | 02 / INTEGRATE; level 2 | AI inside familiar software still produces a draft artifact | full-width figure | 02-integrate:fig:release-swimlane | 08 | keep |
| 12 | 02 / INTEGRATE; level 2 | Patient visuals and scientific figures require different checks | two-column table | 02-integrate:tab:figure-types; 02-integrate:tab:image-evidence | 09 | keep |
| 13 | 03 / RESEARCH; level 3 | RESEARCH | section divider | `sldivider{3}{RESEARCH}`; Build a traceable answer from original studies and saved searches. | checkpoint 3 of 7 | keep |
| 14 | 03 / RESEARCH; level 3 | Research quality depends on a traceable chain of decisions | three cards | 03-research: Introduction traceability records (three-card layout; report prose) | 10 | keep |
| 15 | 03 / RESEARCH; level 3 | A clinically important uncertainty becomes researchable only after it is specified | table | 03-research:tab:picots (12-month running question from main.tex) | 11 | keep |
| 16 | 03 / RESEARCH; level 3 | Discovery tools find candidates; a saved database search makes retrieval reproducible | table | 03-research:tab:researchtoolmap; 03-research:fig:retrievallanes | 12 | keep |
| 17 | 03 / RESEARCH; level 3 | A search is auditable when its exact strategy and changes are saved | table | 03-research:tab:searchlog | 13 | keep |
| 18 | 03 / RESEARCH; level 3 | The literature matrix should compare studies, not paper titles | table | 03-research:tab:matrix | 14 | keep |
| 19 | 03 / RESEARCH; level 3 | A research gap remains provisional until retrieval and study differences are checked | full-width figure | 03-research:fig:gapflow | 15 | keep |
| 20 | 03 / RESEARCH; level 3 | Study design and analysis must be set before AI writes code | two-column figure + bullets | 03-research:tab:designmatrix; 03-research:fig:provenance | 16 | keep |
| 21 | 03 / RESEARCH; level 3 | Manuscript audits should reconcile every consequential claim | table | 03-research:tab:claimaudit | 17 | keep |
| 22 | 03 / RESEARCH; level 3 | Journal selection and AI disclosure require a current author-guide check | two-column checklist | 03-research:tab:journalcheck; 03-research:tab:disclosure | 18 | keep |
| 23 | 03 / RESEARCH; level 3 | The end product of AI-assisted research is a verifiable packet | three cards | 03-research: A repeatable TKA rehabilitation exercise (three-card artifact packet) | 19 | keep |
| 24 | 04 / AUTOMATE; level 4 | AUTOMATE | section divider | `sldivider{4}{AUTOMATE}`; Delegate bounded steps with source checks and action gates. | checkpoint 4 of 7 | keep |
| 25 | 04 / AUTOMATE; level 4 | Agents differ from chatbots because they choose actions across steps | full-width figure | 04-automate:fig:control-flow; 04-automate:fig:agent-loop | 20 | keep |
| 26 | 04 / AUTOMATE; level 4 | A bounded evidence packet is a sensible first agent task | full-width figure | 04-automate:fig:evidence-pack | 21 | keep |
| 27 | 04 / AUTOMATE; level 4 | Field-level provenance turns agent output into something reviewable | table | 04-automate:tab:evidence-pack | 22 | keep |
| 28 | 04 / AUTOMATE; level 4 | Approval must occur before an agent causes a consequential side effect | full-width figure | 04-automate:fig:approval-loop | 23 | keep |
| 29 | 04 / AUTOMATE; level 4 | Retrieved text can supply evidence but cannot grant agent authority | full-width figure | 04-automate:fig:injection-path | 24 | keep |
| 30 | 04 / AUTOMATE; level 4 | The agent harness enforces controls that governance has chosen | full-width figure | 04-automate:fig:harness-governance | 25 | keep |
| 31 | 04 / AUTOMATE; level 4 | Test the whole human–agent workflow, including failure and recovery | table | 04-automate: Human-in-the-loop / Testable approval scenarios (four-case table from prose) | 26 | keep |
| 32 | 04 / AUTOMATE; level 4 | Agent autonomy is justified only when a simpler workflow cannot do the job | three cards | 04-automate: Chatbots versus agents / Deciding whether flexible control is justified (three cards) | 27 | keep |
| 33 | 05 / PROTOTYPE; level 5 | PROTOTYPE | section divider | `sldivider{5}{PROTOTYPE}`; Make an idea testable with independent expected results. | checkpoint 5 of 7 | keep |
| 34 | 05 / PROTOTYPE; level 5 | A prototype is useful when it exposes assumptions that can be tested | figure + bullets | 05-prototype:fig:loop; 05-prototype:tab:candidates | 28 | keep |
| 35 | 05 / PROTOTYPE; level 5 | A correct formula can still be the wrong clinical tool | two-column table + bullets | 05-prototype:tab:promfixture; 05-prototype:tab:testmatrix | 29 | keep |
| 36 | 05 / PROTOTYPE; level 5 | Clinical use requires a new handoff decision after prototyping | full-width figure | 05-prototype:fig:handoff | 30 | keep |
| 37 | 06 / DEVELOP; level 6 | DEVELOP | section divider | `sldivider{6}{DEVELOP}`; Evaluate a model for a specified clinical decision. | checkpoint 6 of 7 | keep |
| 38 | 06 / DEVELOP; level 6 | Clinical AI begins with a decision, not a model name | full-width figure | 06-develop:fig:task-chain | 31 | keep |
| 39 | 06 / DEVELOP; level 6 | Measurement agreement does not prove better rehabilitation | full-width figure | 06-develop:fig:motion-chain | 32 | keep |
| 40 | 06 / DEVELOP; level 6 | Labels, exclusions, and patient-level splits determine whether a model score is credible | figure + bullets | 06-develop:fig:partition; 06-develop:tab:data-record | 33 | keep |
| 41 | 06 / DEVELOP; level 6 | Aggregate accuracy hides the errors that matter in practice | table | 06-develop:tab:synthetic-two-by-two | 34 | keep |
| 42 | 06 / DEVELOP; level 6 | Clinical value must be tested with clinicians using the AI | two-column table + bullets | 06-develop:tab:human-ai; 06-develop:fig:evidence-ladder | 35 | keep |
| 43 | 06 / DEVELOP; level 6 | Medical foundation models are starting points that need local evidence | table | 06-develop:tab:model-provenance | 36 | keep |
| 44 | 07 / RESPONSIBLE AI; level 7 | RESPONSIBLE AI | section divider | `sldivider{7}{RESPONSIBLE AI}`; Apply privacy, evidence, verification, oversight and accountability at every level. | checkpoint 7 of 7 | keep |
| 45 | 07 / RESPONSIBLE AI; level 7 | Privacy review begins before patient information reaches a tool | full-width figure | 07-responsible-ai:fig:privacy-flow | 37 | keep |
| 46 | 07 / RESPONSIBLE AI; level 7 | Evidence checks must verify the exact claim, not just its citation | full-width figure | 07-responsible-ai:fig:claim-audit | 38 | keep |
| 47 | 07 / RESPONSIBLE AI; level 7 | Human oversight needs authority to reject or stop an AI action | full-width figure | 07-responsible-ai:fig:oversight-loop | 39 | keep |
| 48 | 07 / RESPONSIBLE AI; level 7 | Clinical, research, publication, and deployment approvals remain separate | two-column table + bullets | 07-responsible-ai:tab:responsibility; 07-responsible-ai:fig:governance-layers | 40 | keep |
| 49 | 07 / RESPONSIBLE AI; level 7 | The five-check safety rail must grow stronger as consequences rise | figure + two-column checklist | 07-responsible-ai:fig:safety-rail; 07-responsible-ai:tab:level-gates | 41 | keep |
| 50 | 07 / RESPONSIBLE AI; level 7 | Key Takeaways | key takeaways | All seven report summaries and keytakeaways (closing four bullets) | 42 | keep |

## Content handling notes

- Pages 01–03 introduce the decision rule, all six work modes, and review burden. Use report terminology and the source safety-rail illustration; do not create a new clinical risk model.
- ASK pages 04–07 produce usable prompts and checks. Page 04 may retain the 90/100 guideline and 78/100 attending-plan study callout with both endpoint labels. Page 05 can render the six-field report prompt anatomy plus uncertainty/review wording from report prose. Page 06 labels chaining and think-first teaching as proposed.
- INTEGRATE pages 08–09 combine document, spreadsheet, chart, presentation, Canva/patient-education and scientific-figure controls. Page 09 can keep the 24-image study's annotation/usability limitation with its study rubric; the visual remains a comparison table, not a generated anatomy picture.
- RESEARCH pages 10–19 retain the full practical tool route: STORM, PubMed/Scopus, Consensus, ResearchRabbit, Connected Papers, Gemini Notebook, Obsidian, Stanford Agentic Reviewer and Elsevier Journal Finder. Use a small selection of tools on each relevant page; preserve each tool's artifact and check. Do not imply the full sequence was clinically evaluated. Page 16 prioritizes estimand, eligibility/time zero, data dictionary/missingness and analysis review. Page 17 distinguishes source/analysis reconciliation from AI reviewer suggestions. Page 19 presents the six saved records as three paired cards.
- AUTOMATE pages 20–27 distinguish chat, fixed workflow and conditional tool use. Use Claude Cowork only as the report's dated product example. Reuse report field-level evidence and exact-action approval material. Page 26's four synthetic tests are source omission/conflict, malicious instruction, unauthorized side effect, and reject/recover; no invented pass rate.
- PROTOTYPE pages 28–30 retain narrow orthopedic candidate tasks and independent expected outputs. Mention Claude Code, Colab, AI Studio and Lovable in notes or the task/tool cue where supported. Do not turn a source scoring fixture into a patient result or clinical score recommendation.
- DEVELOP pages 31–36 cover intended use, motion measurement, data/labels, leakage, task-matched metrics, clinician-with-AI evaluation and model provenance. If page 34 uses numbers, copy exactly the report's **1,000 synthetic examinations**, 10% versus 50% prevalence, fixed 90% sensitivity/specificity, 50% versus 90% PPV. Page 35 keeps Anderson's 24 clinicians/175 cases and 0.90→0.94 AUC distinct from Prucker's two-reader speed result, with no patient-benefit claim. Page 36 identifies exact model families and leaves Medical ThaiLLM unresolved rather than inventing a model.
- RESPONSIBLE AI pages 37–41 apply all five checks. Privacy is the whole data flow; keep DICOM/metadata and contextual identifiers in notes. Governance wording is report-grounded education, not new legal advice or a claim of local authorization. Page 41 shows five checks in a table or two lists of three/two items, not six crowded bullets.
- Final page 42 is titled **Key Takeaways** and uses four practical actions from the approved closing page and report summaries: state the task/artifact; choose necessary capability; name evidence/check/reviewer; retain a draft or defer where authority/evidence is absent. Nothing follows it.

## Topic coverage

All report sections and subsections are represented through the following grouped teaching pages. Introductory audience/scope/objective sections support the opening and speaker notes; summaries supply the final takeaways. Detailed study methods and long source ledgers remain in reports. This preserves approved presentation scope without creating appendix or References frames.

| Report | Source section and its subsections | Plan pages | Treatment |
|---|---|---|---|
| 01-ask | **Introduction**<br>Learning objectives and research questions; Audience and relation to orthopedic work; Scope and conventions | 04–07 | keep, condensed; full detail in report |
| 01-ask | **Practical orthopedic uses: unfamiliar concepts, guidelines, treatment comparisons, journal clubs, case conferences, checklists, teaching, and patient explanations.**<br>A bounded task and a reviewable artifact; Choose a named tool and a first task; What the original orthopedic evaluations measured; Patient explanations and educational drafts; Running example: a source-bounded explanation; A practical acceptance test for each artifact; Choosing the narrowest useful Level 1 task | 04 | keep, condensed; full detail in report |
| 01-ask | **Prompt design for clinical and academic questions: task, context, constraints, output format, and uncertainty.**<br>What a prompt can and cannot control; Measured prompt sensitivity in orthopedics; Two synthetic prompts and a repeatable check; How to inspect prompt changes without confusing form with evidence | 05 | keep, condensed; full detail in report |
| 01-ask | **Prompt chaining: define the question, extract information, compare, critique, verify, and reach a human conclusion.**<br>A sequence of bounded transformations; Evidence for independent checking and limits of chaining; Worked source audit on a synthetic orthopedic question; What an auditable chain must retain; Failure modes at the handoffs | 06 | keep, condensed; full detail in report |
| 01-ask | **Preserving clinical reasoning in resident education: think first, challenge AI, check evidence, and decide independently.**<br>Separate the educational target from output polish; What orthopedic education studies do and do not establish; Physician-plus-AI results depend on workflow; A faculty-observable learning protocol; How to interpret a future learning evaluation | 06 | keep, condensed; full detail in report |
| 01-ask | **AI output as a starting point rather than a source: locate important claims and check original guidelines and papers.**<br>Claim classification and a two-part citation check; Original evidence of fabricated and inaccurate references; Guidelines, applicability, and a synthetic audit; A reproducible claim-audit procedure | 07 | keep, condensed; full detail in report |
| 01-ask | **Summary** | 42 | keep, condensed; full detail in report |
| 02-integrate | **Introduction**<br>Learning objectives and research questions; Audience and relation to orthopedic work; Scope and conventions | 01–03 | keep, condensed; full detail in report |
| 02-integrate | **AI in documents and spreadsheets: drafting, summarizing, tabulating, and checking orthopedic work products.**<br>What changes when AI is embedded; A four-platform orthopedic artifact chain; Document drafting and the orthopedic source boundary; Spreadsheet meaning, formula mechanics, and lineage; What evidence of productivity does and does not show; A three-pass verification protocol | 08 | keep, condensed; full detail in report |
| 02-integrate | **AI in slides and presentation workflows for teaching and conferences.**<br>A presentation is a chain of claims; Documented production actions and their conditions; Two synthetic orthopedic presentations; Legibility, access, and the evidence gap; Choosing an output that can be corrected | 08 | keep, condensed; full detail in report |
| 02-integrate | **Canva and similar visual tools for patient education, rehabilitation timelines, posters, and illustrations.**<br>Designing an instruction without inventing it; Original studies measure different outcomes; Interpreting the outcome hierarchy; A blank timeline as a worked control | 09 | keep, condensed; full detail in report |
| 02-integrate | **Scientific figures versus decorative images: anatomy, orientation, labels, implants, and misleading generated details.**<br>Classify the claim before evaluating the picture; What original image studies measured; A synthetic implant-image audit; An eight-point figure record | 09 | keep, condensed; full detail in report |
| 02-integrate | **Review and approval workflow for AI-assisted documents, tables, and visuals before sharing.**<br>Review, approval, and roles; Plan and generate with controlled inputs; Trace, calculate, and inspect; Acceptance criteria by artifact; Disclosure, release, and re-review; The decision record and its limits | 08–09 | keep, condensed; full detail in report |
| 02-integrate | **Summary** | 42 | keep, condensed; full detail in report |
| 03-research | **Introduction**<br>Learning objectives and research questions; Audience and relation to orthopedic work; Scope and conventions; The traceability thread across the research pathway; Tools to open and artifacts to keep; A repeatable TKA rehabilitation exercise | 10 | keep, condensed; full detail in report |
| 03-research | **From clinical problem to research question**<br>The question is a decision boundary; A bounded AI-assisted formulation sequence; STORM as an example with a strict evidence boundary; Record the reasoning behind the final question | 11 | keep, condensed; full detail in report |
| 03-research | **Literature search and discovery**<br>Reproducibility requires a saved strategy; Supplementary discovery has a different evidentiary role; Translate, test, and archive a search | 12–13 | keep, condensed; full detail in report |
| 03-research | **Evidence synthesis and research gaps**<br>The study is the unit of comparison; From a matrix to a provisional gap; Gemini Notebook and extraction error; Resolve apparent agreement and disagreement | 14–15 | keep, condensed; full detail in report |
| 03-research | **Study design, data collection, and analysis**<br>Specify the estimand before selecting an analysis; Build a data dictionary and provenance chain; AI assistance under methodological control; Operational review of AI-drafted analysis work | 16 | keep, condensed; full detail in report |
| 03-research | **Manuscript drafting and audit**<br>Trace claims, numbers, and references; Reviewer-style AI feedback has a narrow evidence base; Make the citation and interpretation audit reproducible | 17 | keep, condensed; full detail in report |
| 03-research | **Submission and disclosure**<br>Generate a shortlist, then check the journal; Policies differ by publisher, journal, and role; Maintain a submission record that survives policy changes | 18 | keep, condensed; full detail in report |
| 03-research | **Summary** | 19–42 | keep, condensed; full detail in report |
| 04-automate | **Introduction**<br>A practical platform choice; Learning objectives and research questions; Audience and relation to practice; Scope, evidence, and conventions | 20 | keep, condensed; full detail in report |
| 04-automate | **Chatbots versus agents: goals, plans, subtasks, file access, tool use, actions, and progress checks**<br>Operational definitions; The goal--action--observation loop; Evidence from agent benchmarks; A miniature orthopedic evidence task; Deciding whether flexible control is justified | 20 | keep, condensed; full detail in report |
| 04-automate | **Practical multi-step orthopedic research and administrative workflows; assess Claude Cowork as the source plan's example**<br>Select a bounded task before selecting a product; Run a bounded journal-club task in Claude Cowork; Source-linked evidence pack; What component studies actually measured; An administrative checklist without delegated authority; Claude Cowork as a dated product example; Worked field-level audit of a draft matrix | 21–22 | keep, condensed; full detail in report |
| 04-automate | **Human-in-the-loop design: review points, approval before consequential actions, and recovery from errors**<br>Two meanings of human review; Action classes and review authority; Why a person in the loop is not enough; Error recovery, interruption, and evaluation; Testable approval scenarios | 23–26 | keep, condensed; full detail in report |
| 04-automate | **The capability–autonomy–risk gradient: reading, drafting, file modification, publication, and clinical action**<br>A teaching gradient rather than a measured scale; Untrusted text as a route to tool misuse; What attack benchmarks can and cannot tell a hospital; Controls to test, not merely list; A structured threat test for the synthetic workflow | 24 | keep, condensed; full detail in report |
| 04-automate | **Agent harness and governance: permissions, logging, traceability, data boundaries, and responsibility in clinical research**<br>A runtime harness and an institutional decision layer; Clinical research responsibilities and data context; A synthetic run with a traceable record; Govern, map, measure, manage; Acceptance, monitoring, and change control | 25–26 | keep, condensed; full detail in report |
| 04-automate | **Summary** | 27–42 | keep, condensed; full detail in report |
| 05-prototype | **Introduction**<br>Research questions and learning objectives; Audience and relation to orthopedic work; Scope and conventions | 28 | keep, condensed; full detail in report |
| 05-prototype | **AI-assisted prototyping and ``vibe coding'': the roles of Claude Code, Google Colab, Google AI Studio, and Lovable**<br>What the tools produce; A reproducible follow-up-date exercise; Data and publication boundaries; A synthetic comparison task; A comparable demonstration protocol | 28 | keep, condensed; full detail in report |
| 05-prototype | **The describe--generate--test--refine loop, with requirements and acceptance checks set by clinicians**<br>Start with an intended use; A synthetic acceptance case; Review, revise, and preserve the failure record; Keep the test oracle independent | 28 | keep, condensed; full detail in report |
| 05-prototype | **Orthopedic workflow prototypes: pre-operative checklist, rehabilitation countdown, follow-up scheduler, resident quiz, and journal-club generator**<br>Select a narrow candidate; Why a checklist is more than an interface; Education and research preparation; Stage each candidate by action and audience | 28 | keep, condensed; full detail in report |
| 05-prototype | **Calculation and research prototypes: clinical scores, PROM scoring, risk screening, CRFs, and research dashboards**<br>Select the source before implementing the form; A published scoring fixture, not a patient result; Research forms and dashboards; Interpretation is part of the specification | 29 | keep, condensed; full detail in report |
| 05-prototype | **Prototype verification: formulas, logic, edge cases, security, usability, clinical validity, and error handling**<br>Different questions require different evidence; Failure-focused test design; Security, usability, and clinical evidence; What a failed test should trigger | 29 | keep, condensed; full detail in report |
| 05-prototype | **Handoff from prototype to a clinical product with IT and software engineering review**<br>Make the next decision reviewable; Regulatory and operational triage; The stopping decision; Define the evidence gate for the next stage | 30 | keep, condensed; full detail in report |
| 05-prototype | **Summary** | 42 | keep, condensed; full detail in report |
| 06-develop | **Introduction**<br>Learning objectives and research questions; Audience and relation to orthopedic work; Scope and conventions; The evidence path | 31 | keep, condensed; full detail in report |
| 06-develop | **Orthopedic use cases: fracture detection, osteoarthritis grading, segmentation, landmarks, alignment, implant identification, and pre-operative planning**<br>Named systems and the orthopedic work they can support; Fracture detection and localization; Grading, implant identity, and measured anatomy; From components to a plan | 31 | keep, condensed; full detail in report |
| 06-develop | **Motion and rehabilitation use cases: gait, posture, range of motion, video, wearables, and monitoring**<br>Camera and inertial measurements; Longitudinal monitoring and intervention evidence; A synthetic evaluation sequence | 32 | keep, condensed; full detail in report |
| 06-develop | **Data and ground truth: clinical question, dataset origin, annotation protocols, reference standards, and sufficient sample coverage**<br>Origin, representation, and the denominator; Annotation, adjudication, and label uncertainty; Independent partitions and leakage | 33 | keep, condensed; full detail in report |
| 06-develop | **Evaluation beyond accuracy: sensitivity, specificity, predictive values, calibration, subgroup performance, failure cases, and dataset shift**<br>A synthetic prevalence calculation; Orthopedic failure patterns hidden by a mean; Shift, monitoring, and change control | 34 | keep, condensed; full detail in report |
| 06-develop | **Internal and external clinical validation: human-plus-AI performance and effects on actual workflow**<br>Three original studies, three distinct results; Toward prospective consequences | 35 | keep, condensed; full detail in report |
| 06-develop | **Multimodal models and data: imaging, notes, laboratory results, PROMs, gait, video, and wearables; verify the plan's MedGemma, MedSAM2/MedSAM3, and Medical ThaiLLM examples**<br>A decision-time boundary; Foundation and segmentation models by exact name | 36 | keep, condensed; full detail in report |
| 06-develop | **The orthopedic surgeon's role in selecting the problem, creating labels, assessing evidence, and deciding whether a model should be built or used**<br>Clinical work at each gate; Build, evaluate an existing tool, or defer | 31–36 | keep, condensed; full detail in report |
| 06-develop | **Summary** | 42 | keep, condensed; full detail in report |
| 07-responsible-ai | **Introduction**<br>Research questions and learning objectives; Audience and relation to orthopedic practice; Scope, source hierarchy, and conventions | 37–41 | keep, condensed; full detail in report |
| 07-responsible-ai | **Privacy before prompting**<br>Scope and definitions; Image and metadata de-identification mechanism; Synthetic, summarized, and aggregate alternatives; Data-flow and approval before product selection; Misconceptions, limits, and disagreements | 37 | keep, condensed; full detail in report |
| 07-responsible-ai | **Evidence before answers**<br>Definition and step-by-step claim audit; Original evidence on fabricated or inaccurate references; Worked synthetic audit; Limits and misconceptions | 38 | keep, condensed; full detail in report |
| 07-responsible-ai | **Human oversight and automation bias**<br>Definitions and why model accuracy is not clinician-with-AI performance; What original studies measured; Oversight mechanism and orthopedic worked example; Misconceptions and trade-offs | 39 | keep, condensed; full detail in report |
| 07-responsible-ai | **Accountability in care and research**<br>Distinct responsibilities and controls; Synthetic orthopedic example: different approvals for different actions; Practical responsibility matrix and failure handling; Misconceptions and trade-offs | 40 | keep, condensed; full detail in report |
| 07-responsible-ai | **Thai PDPA and institutional governance**<br>Definitions and source hierarchy; Legal path for a particular clinical or research use; Dated legal-source ledger and limits; Worked synthetic orthopedic data-flow example; Misconceptions, evidence and trade-offs | 37–40 | keep, condensed; full detail in report |
| 07-responsible-ai | **The five-check safety rail across six levels**<br>Definitions, mechanism and decision rule; Six synthetic applications; Evidence for the need to test the workflow, and limits of the rail; Trade-offs and misconceptions | 41 | keep, condensed; full detail in report |
| 07-responsible-ai | **Summary** | 42 | keep, condensed; full detail in report |

## Unused illustrations

All chosen figures are intended for editable TikZ copying, not PDF cropping. No external raster illustration is required. The following source illustrations are unused as standalone visuals: they overlap selected diagrams, contain detail beyond the approved 42-page teaching scope, or are dense evidence tables better kept in the report. Their substantive lessons remain in the topic mapping and presenter notes. This is an illustration exclusion list, not skipped presentation topics.

| Report / file | Unused illustration labels | Reason |
|---|---|---|
| 01-ask/report/_p1.tex | `tab:chattools`, `fig:explanationloop`, `tab:promptlimits` | Duplicate workflow, detailed component evidence or implementation record; omitted to preserve focus and readability |
| 01-ask/report/_p2.tex | `tab:cove`, `tab:errorchain`, `tab:educationendpoints`, `tab:refstudies` | Duplicate workflow, detailed component evidence or implementation record; omitted to preserve focus and readability |
| 02-integrate/report/_p1.tex | `tab:namedtools`, `fig:source-artifact`, `tab:document-tasks`, `fig:sheet-lineage`, `tab:task-evidence` | Duplicate workflow, detailed component evidence or implementation record; omitted to preserve focus and readability |
| 02-integrate/report/_p2.tex | `tab:chart-provenance`, `fig:slide-release` | Duplicate workflow, detailed component evidence or implementation record; omitted to preserve focus and readability |
| 02-integrate/report/_p3.tex | `fig:protocol-visual`, `tab:education-studies`, `tab:timeline-ledger` | Duplicate workflow, detailed component evidence or implementation record; omitted to preserve focus and readability |
| 02-integrate/report/_p4.tex | `fig:image-audit` | Duplicate workflow, detailed component evidence or implementation record; omitted to preserve focus and readability |
| 02-integrate/report/_p5.tex | `tab:release-gates` | Duplicate workflow, detailed component evidence or implementation record; omitted to preserve focus and readability |
| 03-research/report/_p1.tex | `fig:questionflow`, `tab:stormboundary`, `tab:searchroutes`, `tab:extractionaudit` | Duplicate workflow, detailed component evidence or implementation record; omitted to preserve focus and readability |
| 03-research/report/_p2.tex | `tab:missingness`, `fig:manuscriptflow`, `tab:reviewerscope` | Duplicate workflow, detailed component evidence or implementation record; omitted to preserve focus and readability |
| 04-automate/report/_p1.tex | `tab:agent-platforms`, `tab:agent-benchmarks`, `tab:orthopedic-components`, `fig:cowork-boundary` | Duplicate workflow, detailed component evidence or implementation record; omitted to preserve focus and readability |
| 04-automate/report/_p2.tex | `tab:approval-matrix`, `tab:security-evidence`, `tab:action-controls`, `tab:audit-record`, `fig:nist-cycle` | Duplicate workflow, detailed component evidence or implementation record; omitted to preserve focus and readability |
| 05-prototype/report/_p1.tex | `fig:scope`, `tab:tools`, `fig:boundary`, `tab:trace`, `fig:checklist` | Duplicate workflow, detailed component evidence or implementation record; omitted to preserve focus and readability |
| 05-prototype/report/_p2.tex | `fig:scorechain`, `tab:lineage`, `tab:evidencelayers`, `tab:handoff`, `tab:status` | Duplicate workflow, detailed component evidence or implementation record; omitted to preserve focus and readability |
| 06-develop/report/_p1.tex | `tab:named-systems`, `tab:imaging-studies`, `tab:motion-studies` | Duplicate workflow, detailed component evidence or implementation record; omitted to preserve focus and readability |
| 06-develop/report/_p2.tex | `tab:metric-by-task`, `fig:monitor-loop` | Duplicate workflow, detailed component evidence or implementation record; omitted to preserve focus and readability |
| 06-develop/report/_p3.tex | `fig:multimodal-time`, `fig:build-decision` | Duplicate workflow, detailed component evidence or implementation record; omitted to preserve focus and readability |
| 07-responsible-ai/report/_p1.tex | `tab:privacy-options`, `tab:reference-studies`, `tab:oversight-studies` | Duplicate workflow, detailed component evidence or implementation record; omitted to preserve focus and readability |
| 07-responsible-ai/report/_p2.tex | `fig:research-gates`, `tab:pdpa-instruments` | Duplicate workflow, detailed component evidence or implementation record; omitted to preserve focus and readability |

## Open questions

None requiring user input. Author and institutional branding remain blank because the reports provide none. Product, policy and legal specifics retain the reports’ dated scope; no live claims are added.


## Build adaptations

All 50 approved rows are retained, with exactly seven checkpoint dividers. No rows were split or removed. No figures were cropped. Diagram adaptations simplify or reflow source concepts for legibility under the user-approved practical narrative. Native editable safety-rail and patient-partition TikZ are preserved in `assets/figures/`; other conceptual workflows are readable TikZ reflows, cards or table excerpts. Prompt anatomy is a source-bounded worked prompt table rather than a six-box vertical stack. The opening uses the source safety-rail graphic, rather than introducing a new risk model. Page 41 uses the approved three/two-item safety checklist.

Headlines shortened for presentation legibility (same assertion):

| Plan page | Rendered title |
|---|---|
| 1 | Choose AI from the task and its risk |
| 2 | Six work modes, six reviewable artifacts |
| 3 | Start with the output and consequence |
| 4 | Use conversational AI for bounded drafts |
| 5 | Make a prompt easy to inspect |
| 6 | Stage the question and keep intermediate work |
| 7 | A real citation may still fail the claim |
| 8 | Inspect the finished file before release |
| 9 | Check patient visuals and scientific figures |
| 10 | Research quality needs a traceable decision chain |
| 11 | Specify the question before searching |
| 12 | Discover candidates; save reproducible retrieval |
| 13 | Save a search record another researcher can rerun |
| 14 | Compare studies, with source-linked cells |
| 15 | Treat a research gap as provisional |
| 16 | Set the design before AI writes analysis code |
| 17 | Reconcile claims before submission |
| 18 | Check the journal guide and AI disclosure |
| 19 | Finish with a verifiable research packet |
| 20 | An agent chooses the next action |
| 21 | Begin with a bounded evidence packet |
| 22 | Make every extracted field reviewable |
| 23 | Pause before a consequential action |
| 24 | A retrieved paper cannot grant tool authority |
| 25 | The harness enforces; governance decides |
| 26 | Test failure, rejection and recovery |
| 27 | Use autonomy only where the task needs it |
| 28 | A prototype makes assumptions testable |
| 29 | A correct formula can be the wrong clinical tool |
| 30 | Clinical use needs a new handoff decision |
| 31 | Begin with the clinical decision |
| 32 | Measurement agreement is not rehabilitation benefit |
| 33 | Keep related images in one patient partition |
| 34 | Show the errors behind aggregate accuracy |
| 35 | Evaluate clinicians using the AI |
| 36 | Identify medical models by exact provenance |
| 37 | Review privacy before data reaches the tool |
| 38 | Verify the exact claim against the original |
| 39 | Give the reviewer authority to reject or stop |
| 40 | Keep clinical and institutional approvals distinct |
| 41 | Strengthen five checks as consequences rise |
| 42 | Key Takeaways |


## Final visual QA adaptations

Every rendered page was reviewed in the final nine contact sheets, with questionable pages opened individually. All 50 rows remain; no page was split, removed or added. No plan topic was skipped. No figure crop was introduced.

| Rendered page | Final QA change | Reason |
|---|---|---|
| 2 | Explicit two-line safety-rail labels in native TikZ | Keep Human Oversight intact rather than splitting Human between lines |
| 4 | Explicit title breaks before AUTOMATE and DEVELOP | Preserve whole operating-mode names in narrow cards |
| 6 | Identify ChatGPT-4 and the vignette study in the numeric callout; state that no patient outcomes were tested | Attach the 90/100 and 78/100 results to their actual model, task and endpoint |
| 7 | Replace the question-only card with a copyable, source-bounded guideline-extraction prompt | Make the practical artifact directly usable; source: 01-ask/report/_p1.tex, worked guideline-summary exercise; retain the human check in presenter notes |
| 8 | Slightly widen the final node and place Human / conclusion on separate lines | Eliminate midword hyphenation while keeping the staged workflow readable |
| 9 | Reduce the gap above the takeaway by 1 mm | Keep the taller, naturally wrapped audit cards clear of the footer |
| 16 | Correct corporate source label to NLM (2026) | The bibliography author is National Library of Medicine |
| 34 | Condense test-oracle card to Independent result / Clinicians specify normal and failure behavior | Retain independent expected-result meaning without a tall card pushing the source into the footer |
| 4, 7, 9, 14, 20, 22, 23, 25, 26, 29, 30, 32, 34, 35, 46 | Left-align card prose through the existing card helper | Remove stretched interword spacing and most unnecessary hyphenation |

Final official check: `python3 /Users/imtk/.codex/skills/report-to-slides/scripts/build_check.py slides/main.tex` exited **0**, producing **50 pages**. All nine fresh contact sheets were inspected after this final successful build; no clipping, overlap, footer collision, missing glyph or unreadable main content remained.


## Authorized practical completeness revision

The user requested that practical source-plan details appear visibly rather than only in notes. All original 50 frames and comments are retained; the original research-packet frame now explicitly contains all eight requested artifacts. Exactly seven checkpoint divider pages and the progression tracker remain. `presentation.md` is unchanged. New source-based teaching frames, grouped after the indicated original plan page:

| After plan page | Added visible content |
|---|---|
| 2 | Which AI work have you already tried? |
| 4 | Choose a first ASK artifact you can check |
| 6 | Let residents reason before they see AI |
| 8 | Match the design artifact to its source |
| 8 | Recalculate spreadsheet outputs independently |
| 12 | Use citation and author networks as discovery trails |
| 14 | Use a complete literature-matrix schema |
| 15 | Ask what explains agreement or disagreement |
| 17 | Keep manuscript drafting under human authorship |
| 18 | JBJS illustrates why policy date and scope matter |
| 23 | Treat permission as an action-specific risk gradient |
| 28 | Pick a narrow orthopedic prototype candidate |
| 29 | Write acceptance cases before trusting a preview |
| 31 | Define the clinical task before choosing AI |
| 34 | Use a task-matched clinical evaluation checklist |
| 36 | Keep multimodal inputs on the correct side of time |
| 36 | The surgeon defines the problem and the reference |
| 36 | Siriraj AIR: a non-orthopedic service comparison |
| 37 | Inspect identifiers and choose a lower-data alternative |
| 40 | Separate Thai PDPA, ethics and operating permission |

No new clinical results, validated applications or product performance are claimed. Candidate uses and fixtures are labeled. Siriraj AIR is an explicitly non-orthopedic institutional comparison supported by the inspected primary source in `siriraj-source.md`; unsupported hospital totals and authorization claims are omitted. No figure crops were introduced.

Three additional source-workflow frames make the audit’s finer details visible: linked Obsidian/source/claim records and Stanford-reviewer scope; prototype tool surfaces and inspectable outputs; clinician/engineer/IT/institutional handoff and maintenance evidence. Original clinical evaluation now explicitly compares model alone, human alone and human+AI. The clinical-task menu includes mask/landmark/degree/no-output and catalog-coverage checks.

Revision build result: **73 pages**, 65 content frames, one cover and exactly seven checkpoint pages. Official `build_check.py` exits 0. All 65 content frames have source lines and all 73 frames have presenter notes. Final frame order is recorded in `build/revised-frame-map.json`. All originally reviewed comments, cover and tracker are retained. Independent visual review follows the build.


## Final expanded-deck QA

Current final deck: **73 pages**, 65 sourced content frames, exactly seven checkpoint pages and one cover; 73 presenter notes. All 42 plan topics and all major DOCX teaching groups are included, with the current map in `coverage-verification.md`. Earlier 50-frame counts and page references above describe the initial delivery only.

| Current final page | QA correction |
|---|---|
| 20–21 | Make STORM's viewpoint/question-refinement role explicit; separate Consensus study discovery and correct source links |
| 24 | Retitle the synthetic exercise Audit an illustrative literature matrix; the following frame supplies the complete locator/status schema |
| 26 | Correct corporate AHRQ attribution |
| 32 | Include journal timing among shortlist checks |
| 33 | Correct the corporate policy source label to JBJS |
| 36 | Make goal, plan and subtasks visible in the agent card |
| 43 | Include the planned misleading-citation acceptance case |
| 48 | Make the DOCX sepsis-screen candidate visible, bounded by an exact validated rule/version/units requirement |
| 52 | Include source/version and data flow in the handoff artifact |
| 57 | Make views, sites/devices, age, severity and implant coverage visible |
| 60 | State the two-reader study's nonsignificant AUC change beside its speed result |
| 61 | Include the MedSAM3 preprint source link |
| 62 | Make later PROM/readmission exclusion from predictor inputs explicit |

All 13 contact sheets were reviewed, with dense/questionable pages opened individually and page 36 reopened after the final one-line content adjustment. No clipping, footer collision or main-content legibility defect remains. No crop, page split or removal was needed during this QA pass. The final official build checker exits **0** for 73 pages; see `VALIDATION.md`.

## User-requested audience opening — 13 November 2026

Inserted two slides as pages 2–3 after the cover: a centered Thai audience question, then the same question surrounded by the six supplied prompts in bubbles. Both use the standard content footer with no selected checkpoint. All former pages 2–73 shift forward by two pages. The cover remains page 1. The prompts are user-supplied discussion questions, so these two slides have no research source line.

## Page 4 diagram revision

Title: The right AI level depends on the task and its risk. Six ascending blue cards with editable line icons use the user-supplied ASK, INTEGRATE, RESEARCH, AUTOMATE, PROTOTYPE and DEVELOP descriptions. The lower bar reads More Capability → More Autonomy → More Risk → More Governance. No pages added or removed.

## Opening-page revision — 14 November 2026

Page 4 retains its current six-level diagram and now has a neutral tracker. Removed the former pages 5–7. New page 5 follows the supplied output/consequence decision-tree reference. New page 6 pairs a two-column Level/Tools table, with official identity assets, and the five-part Responsible AI safety rail. Both new pages have neutral trackers. The ASK checkpoint now begins on page 7; all former pages 8–75 follow unchanged, with page numbers reduced by one. The deck contains 74 pages. Logo provenance and text-only project identities are documented in `assets/logos/README.md` and `sources.json`.

### Follow-up revisions — 14 November 2026

Removed the four numbered risk factors from page 5. Page 6 now follows pages 8–9: the standard frame title, white background, booktabs rules, and existing typography. Hermes Agent joins Claude Cowork under AUTOMATE. The Stanford reviewer S mark and color ThaiLLM mark match the supplied references; Scopus is removed from this overview. Both tables, all six level rows, and the neutral tracker remain.


### DEVELOP model additions — 15 November 2026

Added the user-requested SKELEX and MedSigLIP to page 6 (level overview), page 57 (DEVELOP gallery) and page 65 (exact provenance table), with corresponding presenter notes and official source links. No frames added or removed. SKELEX: MAE-pretrained musculoskeletal X-ray foundation model with reconstruction/anomaly-map and downstream fine-tuning code. MedSigLIP: medical image/text embeddings for classification and retrieval, without text generation. Both remain developer starting points requiring task-specific local evaluation. Exact text names are used for both new gallery entries. Sources checked: https://github.com/skhoha/SKELEX and https://developers.google.com/health-ai-developer-foundations/medsiglip/model-card.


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
