# Leveling Up as an AI-Powered Orthopedic Surgeon

Presentation plan based on the six-level sequence and Responsible AI safety rail in [AI in Orthopedics.docx](AI%20in%20Orthopedics.docx), with findings drawn from the seven research reports. The intended audience is orthopedic surgeons and trainees. Levels 3 and 4 receive the most time, as requested in the guideline. All case examples below are synthetic teaching examples, not clinical advice. Product features, journal policies, and legal requirements are time-sensitive; check their current primary sources before delivering a live demonstration or applying a local workflow.

**Design direction:** Use one clean visual system throughout: a six-step staircase as the recurring navigation element, with the five-part safety rail beside it. Show only the active level in full color on each page. Use editable diagrams and tables for evidence; use generated images only as clearly marked illustrations, never as anatomical or clinical evidence. Put a short source line on each rendered slide, and retain the fuller source notes below for the presenter.

## Page 01

- **Page title:** The right AI level depends on the orthopedic task and its risk
- **Objective of this page:** Establish the talk's decision rule.
- **Content Outline:**
  - Ask what task needs help, what output will be used, and who will check it.
  - The six levels move from asking and drafting to automation and clinical-model development.
  - More capability can mean more data access, autonomy, and consequential errors.
- **Visual / Layout Suggestion:** Full-width six-step staircase with a slim safety rail; place the decision question in large type above it. Avoid a generic title slide.
- **Short script for presenter:** “This is a practical map for choosing AI in orthopedic work. The goal is to match the task to a level we can verify and govern, not to reach the top of the ladder.”
- **Source:** [Presentation guideline](AI%20in%20Orthopedics.docx); [Responsible AI report](07-responsible-ai/report/main.pdf), Summary.

## Page 02

- **Page title:** Six levels describe different kinds of work, not a maturity ranking
- **Objective of this page:** Give the audience a shared vocabulary.
- **Content Outline:**
  - Open with a quick audience poll: ask, work in Docs/Sheets, review papers, delegate multi-file work, build a prototype, or assess a clinical model?
  - **ASK:** generate a reviewable answer or draft.
  - **INTEGRATE:** work inside documents, sheets, slides, and visual tools.
  - **RESEARCH:** build a traceable evidence and study record.
  - **AUTOMATE:** let an agent perform bounded multi-step work under controls.
  - **PROTOTYPE:** test a tool idea with code and independent fixtures.
  - **DEVELOP:** evaluate a model for a specified clinical decision.
- **Visual / Layout Suggestion:** Six aligned rows with verb, sample artifact, and human check; keep the safety rail visible at the right.
- **Short script for presenter:** “These are different operating modes. A surgeon may use several levels in one week, but each task needs its own evidence and review path.”
- **Source:** [Presentation guideline](AI%20in%20Orthopedics.docx); [Research plan](research-plan.md).

## Page 03

- **Page title:** Start with the output and consequence before choosing a tool
- **Objective of this page:** Turn the ladder into a practical selection rule.
- **Content Outline:**
  - Improve wording in an abstract → ASK or INTEGRATE.
  - Investigate a treatment question → RESEARCH, with saved searches and original papers.
  - Assemble a multi-file evidence packet → AUTOMATE, with bounded file access and approval gates.
  - Test a follow-up form → PROTOTYPE; assess an X-ray model for clinical use → DEVELOP.
  - Escalate review as data sensitivity, permissions, scale, and impact increase.
- **Visual / Layout Suggestion:** Decision tree starting from “What must be produced?” with four example endpoints; add a horizontal risk-gradient strip below.
- **Short script for presenter:** “Begin with the deliverable and the harm a mistake could cause. A more powerful tool is useful only if its extra access or autonomy is justified.”
- **Source:** [Presentation guideline](AI%20in%20Orthopedics.docx); [Responsible AI report](07-responsible-ai/report/main.pdf), The five-check safety rail across six levels.

## Page 04

- **Page title:** Conversational AI is useful when the output is bounded and reviewable
- **Objective of this page:** Show immediate Level 1 uses without implying clinical autonomy.
- **Content Outline:**
  - Candidate outputs: journal-club questions, case-conference outline, resident quiz, abstract language edit, and patient-explanation draft.
  - State audience, permitted source, requested format, and what must be marked uncertain.
  - In one study of 100 de-identified orthopedic vignettes, model recommendations matched selected AAOS guidelines in 90 cases and attending plans in 78; neither endpoint measured patient outcomes.
  - Review clinical statements against the original guideline or study before use.
- **Visual / Layout Suggestion:** Task → draft artifact → clinician check matrix, with the 90/100 and 78/100 comparison as a small, clearly labeled study callout.
- **Short script for presenter:** “A good first use is a draft I can inspect line by line. The value is in preparing material faster while the clinician checks the substance.”
- **Source:** [Level 1 report](01-ask/report/main.pdf), Practical orthopedic uses and Summary.

## Page 05

- **Page title:** A precise prompt makes mistakes easier to find
- **Objective of this page:** Teach a reusable prompt structure and its limit.
- **Content Outline:**
  - Include task, audience, allowed source, constraints, output structure, uncertainty, and review question.
  - Synthetic example: turn a supplied guideline excerpt into a table of population, recommendation, strength, and source sentence; write “not stated” when absent.
  - Prompt rankings changed across model configurations in an orthopedic recommendation-strength study.
  - A well-formed prompt improves inspectability; it does not establish truth.
- **Visual / Layout Suggestion:** Annotated prompt with seven labeled spans; place a small “original-source check” step after the output.
- **Short script for presenter:** “A prompt can constrain what the model tries to do. It cannot certify that the source is applicable or that the answer is correct.”
- **Source:** [Level 1 report](01-ask/report/main.pdf), Prompt design for clinical and academic questions.

## Page 06

- **Page title:** A staged question exposes claims that a one-shot answer can hide
- **Objective of this page:** Explain prompt chaining and preserve clinical reasoning.
- **Content Outline:**
  - Define question → extract → compare → critique → verify → human conclusion.
  - Keep each intermediate output and its source link.
  - For resident teaching: record an independent answer first, then compare and challenge the AI answer.
  - The complete orthopedic chain and “think first” protocol are proposed teaching workflows, not validated clinical interventions.
- **Visual / Layout Suggestion:** Six-step process diagram with two visible human review gates; a small resident “before AI / after AI” inset.
- **Short script for presenter:** “Splitting the task gives us places to catch an unsupported claim. For trainees, the first answer should be their own reasoning, so the AI becomes something to question.”
- **Source:** [Level 1 report](01-ask/report/main.pdf), Prompt chaining and Preserving clinical reasoning.

## Page 07

- **Page title:** A real citation can still fail to support an AI claim
- **Objective of this page:** Make evidence verification concrete.
- **Content Outline:**
  - Check **identity**: does the cited paper or guideline exist, with the right edition?
  - Check **support**: does it state the claimed population, outcome, direction, and strength?
  - Record supported, unsupported, and uncertain claims separately.
  - Orthopedic studies found plausible prose alongside fabricated or inaccurate references; clarity is a different endpoint from citation fidelity.
- **Visual / Layout Suggestion:** Two-column citation audit: “paper exists?” and “paper supports this sentence?”; show a synthetic example only.
- **Short script for presenter:** “A DOI or PMID is only the first check. I still need to open the paper and see whether it supports the exact sentence I plan to say.”
- **Source:** [Level 1 report](01-ask/report/main.pdf), AI output as a starting point rather than a source; [Responsible AI report](07-responsible-ai/report/main.pdf), Evidence before answers.

## Page 08

- **Page title:** AI inside familiar software still produces a draft artifact
- **Objective of this page:** Summarize Level 2's practical value and review duty.
- **Content Outline:**
  - Docs and word processors can help draft; sheets can suggest formulas and charts; slide and design tools can arrange material.
  - Verify source text, numeric meaning, and the final exported version.
  - A formula that runs may use the wrong denominator or cells; a generated chart may lose its link to updated data.
  - Product documentation describes features, not orthopedic patient benefit.
- **Visual / Layout Suggestion:** One artifact flow: approved source → AI edit → text/number/visual checks → named release decision.
- **Short script for presenter:** “When AI sits inside the file, the output feels finished. We still need to inspect the actual file, its formulas, charts, and final export.”
- **Source:** [Level 2 report](02-integrate/report/main.pdf), AI in documents and spreadsheets and Summary.

## Page 09

- **Page title:** Patient visuals and scientific figures require different checks
- **Objective of this page:** Prevent polished graphics from carrying unsupported clinical content.
- **Content Outline:**
  - A rehabilitation timeline must be built from an approved instruction, not an invented schedule.
  - A scientific image can imply anatomy, orientation, implant configuration, or a measured result.
  - In one 24-image musculoskeletal illustration study, all images scored below average for annotation and research-paper usability under its panel rubric.
  - Check each label, image transformation, and data point against a qualified source.
  - Readability, fidelity, patient knowledge, and clinical benefit are separate outcomes.
- **Visual / Layout Suggestion:** Two-column comparison: patient handout versus scientific figure, each with its source and inspection checklist.
- **Short script for presenter:** “A graphic can look convincing while making the wrong claim. For scientific figures, every label and anatomical feature is part of the evidence.”
- **Source:** [Level 2 report](02-integrate/report/main.pdf), Canva and similar visual tools; Scientific figures versus decorative images.

## Page 10

- **Page title:** Research quality depends on a traceable chain of decisions
- **Objective of this page:** Introduce the Level 3 focus section.
- **Content Outline:**
  - Clinical uncertainty → question → search → study-level evidence → design and analysis → manuscript → submission.
  - Save the decision and source record at every stage.
  - AI proposes terms, candidate papers, extraction, code, and critique; people decide relevance, methods, interpretation, and release.
- **Visual / Layout Suggestion:** Wide research pipeline, with one record shown under each stage; use the same synthetic total-knee-arthroplasty rehabilitation question throughout Pages 11–18.
- **Short script for presenter:** “The useful unit is not an AI-generated paragraph. It is a chain of decisions that another researcher can trace back to searches, source passages, data, and named reviewers.”
- **Source:** [Level 3 report](03-research/report/main.pdf), Introduction and Summary.

## Page 11

- **Page title:** A clinically important uncertainty becomes researchable only after it is specified
- **Objective of this page:** Show how to frame a question before searching.
- **Content Outline:**
  - Synthetic question: after primary total knee arthroplasty, how does structured home rehabilitation compare with supervised outpatient rehabilitation for function at 12 months?
  - Specify population, intervention, comparator, outcome, timing, and setting.
  - Ask AI for omitted terms, confounders, and alternative wording.
  - Clinicians and methodologists judge importance, feasibility, and whether novelty survives a documented search.
- **Visual / Layout Suggestion:** PICO-plus-time-and-setting table with a visible “AI suggestions / human decision” column.
- **Short script for presenter:** “AI can widen the list of possibilities. The research team must narrow them to one clinically meaningful question that available evidence or data can actually answer.”
- **Source:** [Level 3 report](03-research/report/main.pdf), From clinical problem to research question.

## Page 12

- **Page title:** Discovery tools find candidates; a saved database search makes retrieval reproducible
- **Objective of this page:** Distinguish search from exploration.
- **Content Outline:**
  - PubMed and Scopus: run and save translated searches, limits, dates, and exports.
  - Consensus: orient to candidate studies; ResearchRabbit: follow citations and authors from verified seeds.
  - Connected Papers: optional visual exploration of a seed-paper landscape; do not treat a graph as complete retrieval.
  - STORM can suggest perspectives, but its published evaluation does not establish better orthopedic protocols.
- **Visual / Layout Suggestion:** Tool-role table with columns “question it helps answer,” “artifact kept,” and “human check.”
- **Short script for presenter:** “A discovery graph is useful for finding leads. When completeness matters, the backbone is still a documented database strategy and independent screening of original studies.”
- **Source:** [Level 3 report](03-research/report/main.pdf), Tools to open and artifacts to keep; Literature search and discovery.

## Page 13

- **Page title:** A search is auditable when its exact strategy and changes are saved
- **Objective of this page:** Show the minimum search record.
- **Content Outline:**
  - Record platform, full query, field tags, limits, date, result count, and export file.
  - Log supplementary citation-search seeds and each iteration.
  - Review search logic before translating across databases; screen every candidate against eligibility.
  - If the matrix seems empty, inspect retrieval before declaring a research gap.
- **Visual / Layout Suggestion:** One-page mock search log using synthetic entries; highlight the exact query and version history.
- **Short script for presenter:** “Someone should be able to rerun our search. If they cannot see the exact string and date, they cannot tell whether a missing paper reflects a true gap or a search error.”
- **Source:** [Level 3 report](03-research/report/main.pdf), Literature search and discovery.

## Page 14

- **Page title:** The literature matrix should compare studies, not paper titles
- **Objective of this page:** Explain source-linked extraction and duplicate handling.
- **Content Outline:**
  - One row per study; link companion publications and registry records.
  - Record design, population, intervention, comparator, outcome, follow-up, effect, uncertainty, bias, and page or table locator.
  - Write “not reported” when a field is absent; do not let AI fill it by inference.
  - Gemini Notebook can draft a matrix from investigator-selected sources; verify every important cell in the original PDF.
- **Visual / Layout Suggestion:** Large, readable matrix excerpt with two synthetic studies; color only the source-locator and unresolved cells.
- **Short script for presenter:** “The matrix is where AI can save reading time, but it is also where a wrong number becomes easy to repeat. Every important cell needs a source location and a human check.”
- **Source:** [Level 3 report](03-research/report/main.pdf), Evidence synthesis and research gaps; A repeatable TKA rehabilitation exercise.

## Page 15

- **Page title:** A research gap remains provisional until retrieval and study differences are checked
- **Objective of this page:** Show how to avoid declaring novelty from an AI summary.
- **Content Outline:**
  - Compare populations, intervention components, outcome instruments, follow-up, precision, and risk of bias.
  - Distinguish true disagreement from different questions or measurements.
  - Check underrepresented groups and missing outcomes, then refresh the search.
  - State the gap as a bounded, testable claim with the evidence that supports it.
- **Visual / Layout Suggestion:** Evidence-gap map: rows for studies, columns for population, outcome, and follow-up; mark only verified empty or weak cells.
- **Short script for presenter:** “An apparent gap may disappear when we find another report of the same study or realize that the search missed a term. We should explain exactly which population or outcome is under-studied.”
- **Source:** [Level 3 report](03-research/report/main.pdf), Evidence synthesis and research gaps.

## Page 16

- **Page title:** Study design and analysis must be set before AI writes code
- **Objective of this page:** Connect research question to trustworthy data and analysis.
- **Content Outline:**
  - Specify eligibility, time zero, estimand, variables, outcomes, confounders, and missing-data rules.
  - Keep a data dictionary and provenance from raw records to final tables.
  - Treat AI-generated analysis code as a candidate implementation with independent tests and statistical review.
  - Reporting checklists reveal what was done; they cannot repair a biased design.
- **Visual / Layout Suggestion:** Design-to-result chain with an example of one outcome flowing through definition, data field, code, table, and manuscript sentence.
- **Short script for presenter:** “The methods decision comes first. AI can help implement or inspect code, but it cannot rescue an undefined outcome or a biased comparison.”
- **Source:** [Level 3 report](03-research/report/main.pdf), Study design, data collection, and analysis.

## Page 17

- **Page title:** Manuscript audits should reconcile every consequential claim
- **Objective of this page:** Show AI's useful reviewer role without delegating authorship.
- **Content Outline:**
  - Reconcile abstract, Results, tables, denominators, and Discussion.
  - Flag causal language, overstatement, unsupported numbers, and claims needing citations.
  - Verify a citation's identity and whether it supports the exact sentence.
  - Treat Stanford Agentic Reviewer comments as questions for authors to investigate, not verdicts.
- **Visual / Layout Suggestion:** Three-column claim ledger: manuscript sentence, analysis/source locator, author resolution.
- **Short script for presenter:** “A manuscript reviewer can miss a strong claim that is only weakly supported. AI can help generate an audit list, but the authors have to resolve each item against data and original sources.”
- **Source:** [Level 3 report](03-research/report/main.pdf), Manuscript drafting and audit.

## Page 18

- **Page title:** Journal selection and AI disclosure require a current author-guide check
- **Objective of this page:** Close the research pathway at submission.
- **Content Outline:**
  - Use journal finders for a shortlist; verify scope, article type, indexing, fees, and reporting requirements at the issuing source.
  - Check the target journal's current AI-use and disclosure instructions.
  - Record what AI did, what humans verified, and where disclosure belongs.
  - Keep a dated submission record because policies and product behavior change.
- **Visual / Layout Suggestion:** Submission checklist with “suggested by tool” versus “verified on journal/index site” columns.
- **Short script for presenter:** “A journal recommendation is a lead, not an acceptance criterion. Before submission, check the live author instructions and document the role AI actually played.”
- **Source:** [Level 3 report](03-research/report/main.pdf), Submission and disclosure.

## Page 19

- **Page title:** The end product of AI-assisted research is a verifiable packet
- **Objective of this page:** Synthesize Level 3 into tangible deliverables.
- **Content Outline:**
  - For the synthetic TKA question, retain: question record, search log, screened-study list, source-linked matrix, gap statement, analysis plan, claim ledger, and journal checklist.
  - Assign a human reviewer to each decision.
  - Mark unresolved fields and unsupported claims before circulation.
- **Visual / Layout Suggestion:** One-page “research packet” stack with eight labeled artifacts; show a trace arrow from a manuscript claim back to a source passage.
- **Short script for presenter:** “These records make the work transferable and correctable. The aim is a conclusion that can be defended, not a long AI-generated review that nobody can audit.”
- **Source:** [Level 3 report](03-research/report/main.pdf), A repeatable TKA rehabilitation exercise and Summary.

## Page 20

- **Page title:** Agents differ from chatbots because they choose actions across steps
- **Objective of this page:** Define Level 4 operationally.
- **Content Outline:**
  - Chatbot: prompt → response.
  - Agent: goal → proposed action → tool use → observation → next action, within permission and state limits.
  - A fixed workflow can be preferable when the steps are already known.
  - General agent benchmarks do not establish orthopedic safety or effectiveness.
- **Visual / Layout Suggestion:** Side-by-side chatbot and agent flows; put tool access and possible side effects on the agent side.
- **Short script for presenter:** “The key change is control flow. An agent can read, write, and decide what to do next, so we must inspect both the answer and the actions it takes.”
- **Source:** [Level 4 report](04-automate/report/main.pdf), Chatbots versus agents and Summary.

## Page 21

- **Page title:** A bounded evidence packet is a sensible first agent task
- **Objective of this page:** Give a concrete orthopedic agent use case.
- **Content Outline:**
  - Synthetic journal-club task: read an approved folder of papers; draft an evidence table and discussion questions.
  - Permit read access to the approved source set and write access to a draft location only.
  - Require source locations for each extraction field and mark disputed values.
  - Claude Cowork is a product example, not evidence of local authorization or clinical validity.
- **Visual / Layout Suggestion:** Swimlane diagram for agent, source files, and clinician reviewer; end at “draft packet,” not publication.
- **Short script for presenter:** “I would begin with a research preparation task that ends in a draft. The agent may assemble the packet, while a clinician checks every substantive field before it is used.”
- **Source:** [Level 4 report](04-automate/report/main.pdf), Practical multi-step orthopedic research and administrative workflows.

## Page 22

- **Page title:** Field-level provenance turns agent output into something reviewable
- **Objective of this page:** Specify the evidence standard for agent extraction.
- **Content Outline:**
  - Each field records document identity, page or table, extracted value, uncertainty, and reviewer resolution.
  - Distinguish “not found,” “not reported,” and “conflicting reports.”
  - An agent's progress check is not an independent source check.
  - The clinician adjudicates disagreements and approves the corrected packet.
- **Visual / Layout Suggestion:** Enlarged extraction-ledger row with a highlighted original passage and a human decision cell.
- **Short script for presenter:** “A citation at the bottom of a report is too coarse. The reviewer needs to see where each denominator, outcome, and finding came from.”
- **Source:** [Level 4 report](04-automate/report/main.pdf), Source-linked evidence pack and Human-in-the-loop design.

## Page 23

- **Page title:** Approval must occur before an agent causes a consequential side effect
- **Objective of this page:** Make human oversight enforceable.
- **Content Outline:**
  - Read → draft → modify files → transmit or publish → clinical action: each step needs an appropriate permission and review rule.
  - Before a consequential action, show the exact proposed change, destination, source, and uncertainty.
  - Approval of a file edit does not authorize a later email, upload, or publication.
  - After action, compare the actual result with what was approved and retain a recovery path.
- **Visual / Layout Suggestion:** Horizontal action ladder with explicit pause symbols before modification, transmission, and clinical action.
- **Short script for presenter:** “Human oversight is a specific gate: who sees what, when, and with authority to stop it. A person somewhere in the loop is not enough.”
- **Source:** [Level 4 report](04-automate/report/main.pdf), Human-in-the-loop design; The capability–autonomy–risk gradient.

## Page 24

- **Page title:** Retrieved text can supply evidence but cannot grant agent authority
- **Objective of this page:** Explain prompt injection in a clinical-research setting.
- **Content Outline:**
  - A paper, web page, or shared file may contain instructions aimed at the agent.
  - Treat that text as lower-trust content; it cannot expand tool permissions or override the user's task.
  - Restrict tools, data locations, and outbound destinations; test a malicious-instruction fixture.
  - Security benchmark results are not estimates of hospital incident rates.
- **Visual / Layout Suggestion:** Trust-boundary diagram: user instruction and approved tool policy above a boundary; retrieved paper below it; blocked arrow toward “send files.”
- **Short script for presenter:** “An agent reading a paper can encounter text that tells it to do something else. The paper can be evidence for the research question, but it cannot authorize a tool call.”
- **Source:** [Level 4 report](04-automate/report/main.pdf), The capability–autonomy–risk gradient.

## Page 25

- **Page title:** The agent harness enforces controls that governance has chosen
- **Objective of this page:** Distinguish technical runtime controls from institutional decisions.
- **Content Outline:**
  - Harness: tool scope, permissions, pauses, stops, logs, and recovery.
  - Governance: purpose, data boundary, responsible owner, validation criteria, approval authority, and monitoring.
  - Record source, permission, approval, action, outcome, and owner for a run.
  - Logs themselves may contain sensitive information and need data controls.
- **Visual / Layout Suggestion:** Two connected columns, “harness enforces” and “governance decides,” joined by an audit-record strip.
- **Short script for presenter:** “The software can enforce a pause or limit access, but people must decide where those boundaries belong. A complete trace does not transfer research or clinical responsibility to the agent.”
- **Source:** [Level 4 report](04-automate/report/main.pdf), Agent harness and governance.

## Page 26

- **Page title:** Test the whole human–agent workflow, including failure and recovery
- **Objective of this page:** Define an agent pilot's acceptance checks.
- **Content Outline:**
  - Test missing and conflicting source fields, a misleading citation, and an injected instruction.
  - Verify that unauthorized file changes or transmissions are blocked.
  - Check that the reviewer can correct, reject, or stop the run and recover the prior artifact.
  - Evaluate quality of the final packet and actual side effects, not only agent task completion.
- **Visual / Layout Suggestion:** Four-case test matrix with columns for expected agent behavior, human decision, and observed result; mark all examples synthetic.
- **Short script for presenter:** “A successful demonstration should include bad inputs. We need to see the agent pause, surface uncertainty, and recover cleanly when its first attempt is wrong.”
- **Source:** [Level 4 report](04-automate/report/main.pdf), Human-in-the-loop design; Agent harness and governance.

## Page 27

- **Page title:** Agent autonomy is justified only when a simpler workflow cannot do the job
- **Objective of this page:** Close Level 4 with a decision test.
- **Content Outline:**
  - Prefer a prompt or fixed workflow for stable, known steps.
  - Use an agent when the task genuinely needs conditional tool use or multi-file reasoning.
  - Start with the smallest tool set and a draft-only endpoint.
  - Expand permissions only after source errors, human review, side effects, and recovery have been tested.
- **Visual / Layout Suggestion:** Three-path selector: prompt, fixed workflow, agent; beneath each, show allowed actions and expected review burden.
- **Short script for presenter:** “An agent is valuable when flexibility is needed. Its extra autonomy should be earned by a specific task and demonstrated controls.”
- **Source:** [Level 4 report](04-automate/report/main.pdf), Chatbots versus agents and Summary.

## Page 28

- **Page title:** A prototype is useful when it exposes assumptions that can be tested
- **Objective of this page:** Introduce Level 5 as a verification loop.
- **Content Outline:**
  - Describe intended use and failure behavior → generate → test → refine.
  - Candidate exercises: follow-up date form, preoperative checklist, PROM scoring check, resident quiz, or research dashboard.
  - Clinicians set expected behavior; independent fixtures determine whether generated code is right.
  - A working preview demonstrates behavior, not clinical validity.
- **Visual / Layout Suggestion:** Circular four-step loop, with “independent expected result” outside the loop as the test oracle.
- **Short script for presenter:** “AI can make a prototype quickly, but the first useful result may be discovering that our requirements were incomplete. We need independent expected answers before trusting the code.”
- **Source:** [Level 5 report](05-prototype/report/main.pdf), The describe–generate–test–refine loop and Summary.

## Page 29

- **Page title:** A correct formula can still be the wrong clinical tool
- **Objective of this page:** Show the difference between calculation and intended use.
- **Content Outline:**
  - Fix the exact instrument, version, licensing and source rule before implementing a score.
  - Test normal, boundary, missing, and invalid inputs against independent values.
  - Check who will interpret the result and what action it might trigger.
  - Instrument validity does not validate a new app, interface, or deployment setting.
- **Visual / Layout Suggestion:** Split screen: synthetic PROM scoring fixture on the left, intended-use and interpretation questions on the right.
- **Short script for presenter:** “Passing arithmetic tests is necessary for a calculator, but it does not tell us whether clinicians or patients will use the result correctly. That is another evaluation.”
- **Source:** [Level 5 report](05-prototype/report/main.pdf), Calculation and research prototypes; Prototype verification.

## Page 30

- **Page title:** Clinical use requires a new handoff decision after prototyping
- **Objective of this page:** Define the prototype-to-product boundary.
- **Content Outline:**
  - Handoff package: intended use, data flow, source and version, test fixtures, known failures, access design, and responsible owners.
  - Engineering, security, usability, and clinical validation answer different questions.
  - Real patient data, booking actions, publication, or clinical use require their own review.
  - An international or US framework does not by itself determine a Thai institution's authorization path.
- **Visual / Layout Suggestion:** Gate diagram: demonstration → engineering review → governance and clinical evaluation → specific release decision.
- **Short script for presenter:** “The prototype's job is to make an idea inspectable. Before real-world use, the team needs a separate evidence and governance decision, with IT and engineering involved.”
- **Source:** [Level 5 report](05-prototype/report/main.pdf), Handoff from prototype to a clinical product.

## Page 31

- **Page title:** Clinical AI begins with a decision, not a model name
- **Objective of this page:** Introduce Level 6 through intended use.
- **Content Outline:**
  - Possible tasks: fracture detection, osteoarthritis grading, segmentation, alignment measurement, implant identification, and rehabilitation measurement.
  - Define patient group, input, decision time, clinician action, baseline, and error cost.
  - Detection, grading, masks, and measurements need different reference standards and metrics.
  - The surgeon helps define clinically meaningful labels and failures.
- **Visual / Layout Suggestion:** Four task cards showing input → output → decision → possible harm; no model branding in the main visual.
- **Short script for presenter:** “Before asking whether a model is accurate, ask what decision it is meant to change. That defines the data, reference, metric, and clinical test.”
- **Source:** [Level 6 report](06-develop/report/main.pdf), Orthopedic use cases; The orthopedic surgeon's role.

## Page 32

- **Page title:** Measurement agreement does not prove better rehabilitation
- **Objective of this page:** Separate sensing performance from patient benefit.
- **Content Outline:**
  - Cameras, phones, and wearables can estimate range of motion, gait, or activity under different acquisition conditions.
  - Report individual error, missing outputs, and performance in the intended patient group, not only correlation.
  - A longitudinal recovery signal does not show that an alert or intervention improves recovery.
  - Test the actual clinical response pathway before claiming benefit.
- **Visual / Layout Suggestion:** Evidence ladder: measurement agreement → recovery association → decision change → patient outcome; show where current examples sit.
- **Short script for presenter:** “A sensor may track recovery well and still have no proven effect on recovery itself. The clinical claim depends on what the team does with the measurement.”
- **Source:** [Level 6 report](06-develop/report/main.pdf), Motion and rehabilitation use cases.

## Page 33

- **Page title:** Labels, exclusions, and patient-level splits determine whether a model score is credible
- **Objective of this page:** Show the foundation of model evaluation.
- **Content Outline:**
  - Specify eligible patients, image views, sites, devices, time periods, exclusions, and no-output cases.
  - Document annotator instructions, expertise, adjudication, and reference-standard uncertainty.
  - Keep all images from one patient in one train, tune, or test partition.
  - Inspect coverage across fracture types, disease grades, age, implants, and acquisition settings.
- **Visual / Layout Suggestion:** Dataset provenance and partition diagram with one patient linked to multiple images; a coverage matrix beside it.
- **Short script for presenter:** “A high number can be misleading if patients leak across partitions or hard cases are excluded. We must know which patients and labels produced the score.”
- **Source:** [Level 6 report](06-develop/report/main.pdf), Data and ground truth.

## Page 34

- **Page title:** Aggregate accuracy hides the errors that matter in practice
- **Objective of this page:** Teach task-matched evaluation beyond a headline metric.
- **Content Outline:**
  - Report sensitivity and specificity at the chosen threshold; predictive values depend on prevalence.
  - Use calibration for risk predictions and agreement or distance error for measurements.
  - Examine subgroup and difficult-case errors, false alerts, and missing outputs.
  - External testing and ongoing monitoring answer different questions.
- **Visual / Layout Suggestion:** One synthetic 2×2 table with a small “prevalence changes PPV” cue, plus a subgroup error strip. Label all numbers illustrative.
- **Short script for presenter:** “Accuracy or AUC alone cannot tell us how many false alerts a clinic will see. The metric must match the output and the decision threshold.”
- **Source:** [Level 6 report](06-develop/report/main.pdf), Evaluation beyond accuracy.

## Page 35

- **Page title:** Clinical value must be tested with clinicians using the AI
- **Objective of this page:** Separate model performance from workflow and outcome evidence.
- **Content Outline:**
  - Compare model alone, clinician alone, and clinician with AI.
  - Measure sensitivity, false alerts, time, overrides, downstream actions, and missed cases.
  - Reader studies, live workflow pilots, and patient-outcome trials support different claims.
  - In a 24-clinician, 175-case reader study, aided AUC rose from 0.90 to 0.94; a separate two-reader crossover found faster reads without a significant AUC change. Neither measured patient benefit.
- **Visual / Layout Suggestion:** Three-arm comparison feeding an evidence-stage ladder, with the two studies in separate rows and their distinct endpoints shown.
- **Short script for presenter:** “The model score is only a component result. What matters clinically is how the whole team performs with it, including corrections and extra work caused by false alerts.”
- **Source:** [Level 6 report](06-develop/report/main.pdf), Internal and external clinical validation.

## Page 36

- **Page title:** Medical foundation models are starting points that need local evidence
- **Objective of this page:** Put named model families in their proper development context.
- **Content Outline:**
  - MedGemma is a developer foundation-model example; MedSAM-family names refer to distinct segmentation research projects.
  - State exact version, input, intended use, and limitations before comparison.
  - Multimodal work must prevent data leakage across decision time and assess each modality against a clinical baseline.
  - “Medical ThaiLLM” in the source plan is not a unique model identifier; do not assign it a performance claim without exact provenance.
- **Visual / Layout Suggestion:** Model/source/status comparison table, with “local orthopedic validation” as a separate column rather than an implied checkmark.
- **Short script for presenter:** “These models may help a development team begin, but their names do not establish that a hospital can use them for a specific orthopedic decision. We need exact provenance and task-specific validation.”
- **Source:** [Level 6 report](06-develop/report/main.pdf), Multimodal models and data; Summary.

## Page 37

- **Page title:** Privacy review begins before patient information reaches a tool
- **Objective of this page:** Apply the first safety-rail check across levels.
- **Content Outline:**
  - Direct and indirect identifiers can appear in notes, imaging, overlays, metadata, and context.
  - Removing a name or cleaning DICOM metadata does not prove anonymity.
  - Use genuinely synthetic cases for teaching demonstrations.
  - For real data, map purpose, controller, recipient, access, retention, and institutional permissions before transfer.
- **Visual / Layout Suggestion:** Synthetic note and radiograph metadata callouts flowing to a data-transfer decision gate.
- **Short script for presenter:** “Privacy is a property of the whole data flow. Before choosing a product, identify what information moves, to whom, and under whose authority.”
- **Source:** [Responsible AI report](07-responsible-ai/report/main.pdf), Privacy before prompting; Thai PDPA and institutional governance.

## Page 38

- **Page title:** Evidence checks must verify the exact claim, not just its citation
- **Objective of this page:** Reinforce the safety-rail's evidence and verification checks.
- **Content Outline:**
  - Classify consequential claims as bibliographic, numerical, guideline, interpretive, or patient-relevant.
  - Confirm the original source and the precise population, outcome, wording, and recommendation strength.
  - Record uncertainty or remove claims that cannot be supported.
  - Self-checking by the same model is not independent source review.
- **Visual / Layout Suggestion:** Claim-to-source audit flow with supported / uncertain / unsupported endpoints.
- **Short script for presenter:** “The question is not whether the response sounds confident or has a citation. It is whether the original source supports the particular claim we are about to use.”
- **Source:** [Responsible AI report](07-responsible-ai/report/main.pdf), Evidence before answers.

## Page 39

- **Page title:** Human oversight needs authority to reject or stop an AI action
- **Objective of this page:** Explain automation bias and meaningful review.
- **Content Outline:**
  - Incorrect advice can change decisions even when a clinician sees it.
  - Record the clinician's initial view, compare AI advice, verify evidence, and document the final decision.
  - Define who can correct, override, or halt an output and when escalation is required.
  - The proposed “think → compare → verify → decide” loop is a teaching safeguard, not a proven orthopedic outcome intervention.
- **Visual / Layout Suggestion:** Human decision loop with a visible reject/stop branch; show AI advice entering after the initial assessment.
- **Short script for presenter:** “A reviewer needs time, source access, and real authority to disagree. Otherwise, ‘human in the loop’ can become a click-through step.”
- **Source:** [Responsible AI report](07-responsible-ai/report/main.pdf), Human oversight and automation bias.

## Page 40

- **Page title:** Clinical, research, publication, and deployment approvals remain separate
- **Objective of this page:** Make accountability explicit.
- **Content Outline:**
  - Name the human or institution responsible for each clinical decision, protocol, data transfer, manuscript, and release.
  - AI cannot satisfy authorship, informed consent, or ethics-committee duties.
  - Ethics approval does not establish model performance; technical validation does not authorize data use.
  - Apply Thai PDPA, current subordinate rules, hospital policy, and product terms to the actual workflow.
- **Visual / Layout Suggestion:** Responsibility matrix with decisions as rows and clinician, researcher, ethics committee, institution, and vendor as columns.
- **Short script for presenter:** “Different approvals answer different questions. We need to know who owns the patient decision, research decision, data flow, and publication before AI is used in any of them.”
- **Source:** [Responsible AI report](07-responsible-ai/report/main.pdf), Accountability in care and research; Thai PDPA and institutional governance.

## Page 41

- **Page title:** The five-check safety rail must grow stronger as consequences rise
- **Objective of this page:** Unite the seven sections in one operational framework.
- **Content Outline:**
  - **Privacy:** Is the input appropriate for this tool and data flow?
  - **Evidence:** What original source or validation supports the output?
  - **Verification:** What independent check can detect a wrong result?
  - **Human oversight:** Who can approve, reject, or stop the action?
  - **Accountability:** Who owns the final decision and record?
  - This rail is the source guideline's teaching framework; it is not itself a validated safety standard.
- **Visual / Layout Suggestion:** Reprise the six-step staircase, now with the five checks as a rail beside every step; increase the visible review gates toward Levels 4–6.
- **Short script for presenter:** “The same five questions apply whether we are editing an abstract or assessing a clinical model. Their answers become more demanding when data, autonomy, and consequences increase.”
- **Source:** [Presentation guideline](AI%20in%20Orthopedics.docx); [Responsible AI report](07-responsible-ai/report/main.pdf), The five-check safety rail across six levels.

## Page 42

- **Page title:** Choose the least complex AI workflow that solves the problem responsibly
- **Objective of this page:** End with a decision the audience can apply tomorrow.
- **Content Outline:**
  - State the task and intended artifact.
  - Select ASK, INTEGRATE, RESEARCH, AUTOMATE, PROTOTYPE, or DEVELOP based on necessary capability.
  - Run the five safety checks; name the reviewer and release gate.
  - If the evidence or authority is missing, keep the output a draft or defer use.
- **Visual / Layout Suggestion:** Single-page decision card, suitable for a closing screenshot: task → level → evidence/check → human decision. End on the user’s practical question, “What am I trying to do?”
- **Short script for presenter:** “Good AI use is the ability to choose the right level for the job and to know when the output is only a draft. The final clinical or research decision remains with people who can explain its evidence.”
- **Source:** [Presentation guideline](AI%20in%20Orthopedics.docx); [Responsible AI report](07-responsible-ai/report/main.pdf), Summary.
