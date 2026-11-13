# Building and Checking Orthopedic Prototypes — Research Notes

Web sources accessed **2026-11-08**. Time-sensitive facts carry **(verified Nov 2026)**. Citations are `[@bibkey]`.

<!-- Scope paragraph: audience, depth, what is in/out. -->

# Level 5 PROTOTYPE — Group a research notes

Scope: topics 1–3 of the approved outline. Audience: orthopedic surgeons and other technical readers new to AI-assisted prototyping. Access date for current product and policy facts: **2026-11-08**. All proposed orthopedic examples below use synthetic data and are design exercises, not tested interventions or clinical recommendations. The FDA material is a **United States** regulatory example, not a statement of Thai law.

## 1. AI-assisted prototyping and “vibe coding”: the roles of Claude Code, Google Colab, Google AI Studio, and Lovable. [group a]

### Definitions and mechanisms

An **AI-assisted prototype** is an executable sketch of an intended workflow that a human can inspect and test. Natural-language generation reduces the effort of making a first version, but the code, interface, data flow, and output still need independent review. “Vibe coding” is a colloquial product term; Google and Lovable use it to describe turning prompts into applications, while Anthropic presents Claude Code as a tool-using coding agent. None of these descriptions is evidence of orthopedic clinical validity. [@google2026studiobuild] [@lovable2026welcome] [@anthropic2026how]

The tools are different *execution environments*, not interchangeable brands of one mechanism. As of 2026-11-08:

| Tool | What the primary source documents | Main review surface | Important boundary |
| --- | --- | --- | --- |
| Claude Code | Terminal-based agent gathers context, edits files, invokes commands and tests, then verifies; permissions and checkpoints govern some actions. | Local code diff, command output, tests, and checkpoints. | It can modify local files and interact with tools; remote actions are not undone by file checkpoints. [@anthropic2026how] |
| Google Colab | Hosted Jupyter notebook executes Python in an account-private virtual machine; AI can generate/transform code and suggest fixes. | Notebook cells, outputs, and AI-suggested diffs. | Notebook sharing and Drive mounting widen access; a mounted Drive can be read by any notebook code. [@google2026colab] |
| Google AI Studio | Google describes prompt-to-app web building and a preview/iteration surface; the March and May 2026 Google announcements describe full-stack web and native Android capabilities. | Generated app preview and code/project state. | The exact feature set, account access, and deployment terms are time-sensitive; the technical docs endpoint could not be fetched by this research browser. [@google2026studiobuild] [@google2026studioio] |
| Lovable | Natural-language web-app construction with editable code, project preview/history, optional Git sync and publishing. | Project preview, editable code, version history, and synced repository. | Publishing creates a live URL; its visibility and security settings require deliberate review. [@lovable2026welcome] [@lovable2026publish] |

Claude Code's official “how it works” page explicitly describes a gather-context → take-action → verify-results loop, file/search/execution tools, and a distinction between reversible local file checkpoints and remote actions that cannot be checkpointed. Its best-practices page asks users to provide concrete verification criteria and inspect evidence such as test output. This supports a clinician-facing workflow where the clinician specifies the problem and checks the resulting behavior, but it does not establish that a clinician can safely deploy the result. [@anthropic2026how] [@anthropic2026best]

Colab is a hosted Jupyter environment; Google's FAQ says its code runs in an account-private virtual machine, notebooks can be shared, runtime state is temporary, and Drive mounting lets notebook code reach files in the connected Drive. Its AI features can generate and transform code and show proposed fixes in a diff view. These are capabilities documented by Google as of access; whether they are available to a particular account or locale can vary. [@google2026colab]

Google's own 2026 announcements describe AI Studio's Build mode generating functional web apps, backing them with Firebase in some workflows, preview editing, and native Android support. The May article also describes Workspace connections and exporting project state to Antigravity. These are *vendor capability claims*, not independently measured quality or health-data assurances. The `ai.google.dev` Build documentation returned an unsupported content type in the research browser, so detailed features or data terms not visible on the fetched Google blog pages remain unverified here. [@google2026studiobuild] [@google2026studioio]

Lovable's current documentation says a project has chat, preview, code and version history and can sync code to Git services. Its publishing guide describes an explicit transition to a live URL and visibility controls. The platform's security scan is a useful development aid, but its own guide says findings do not block publishing by default; a scan cannot substitute for clinical testing or institutional review. [@lovable2026welcome] [@lovable2026publish] [@lovable2026security]

### Data terms, security, and trade-offs

The data boundary depends on the product, plan, account configuration, connected services, and deployment mode. Anthropic's Claude Code data-use page differentiates consumer from commercial terms and says commercial prompts/code are not used for model training by default unless a customer opts in; its consumer choice and retention terms differ. This is a dated, product-specific finding, not permission to enter patient information. [@anthropic2026data]

For Colab, a shared notebook or mounted Drive creates exposure pathways even when the initial code is just a prototype. For Lovable, publishing moves a project from private iteration to a web endpoint with audience settings. For AI Studio, the source reviewed establishes cloud app building, but this research did not verify all account-specific data controls. The appropriate action before any real patient or institutional data is to obtain the organization's data-governance decision, inspect the exact service terms, and choose the allowed environment. This is a risk-based inference from the documented capabilities and source plan, not a claim that any one platform is categorically approved or prohibited. [@google2026colab] [@lovable2026publish] [@anthropic2026data] [@fda2026cds]

Trade-off: a notebook makes calculations and intermediate outputs visible, but it is a poor substitute for a hosted multi-user workflow; a web builder makes an interface quickly, but hosting, access control, and data flows become part of the system; a terminal agent fits a codebase and tests but may be less approachable to a nonprogrammer. These are functional comparisons inferred from the product documentation, not comparative performance findings. [@google2026colab] [@lovable2026welcome] [@anthropic2026how]

### Worked synthetic example

An orthopedic team wants to *demonstrate* a follow-up scheduler without patient data. Give the tool a specification containing synthetic patient IDs, an invented appointment calendar, permitted input date format, time-zone rule, and a required “cannot schedule” state when data are missing. In Colab the team might prototype the date transform in cells; in a web builder it might prototype the front-end form and review screen; in Claude Code a developer might add a function and tests to a local project. In every case, the displayed schedule is a prototype output, not a clinical recommendation. The workflow choice is inferred from the tools' documented surfaces. [@google2026colab] [@lovable2026welcome] [@anthropic2026how]

Reproducible report fixture: use invented operative date **2026-11-01** plus a clinician-supplied **14 calendar-day** exercise interval; the independently calculated display is **2026-11-15**, labelled *draft*. A blank or invalid input produces *cannot calculate* and no booking or message. Colab exposes the intermediate Python calculation; Claude Code can produce a local function, diff and tests; AI Studio or Lovable can produce a form preview whose displayed behavior and underlying code are inspected. Save the prompt/specification, valid and invalid outcomes, and observed data flow. The interval is not a recommendation for patient care, and no four-tool comparison or clinical deployment was performed. [@google2026colab] [@anthropic2026how] [@google2026studiobuild] [@lovable2026welcome]

### Evidence and limits

The product documentation establishes available functions and modes, not orthopedic outcomes. No controlled study reviewed here demonstrates that one of these four tools produces safe orthopedic software from a prompt. Avoid ranking them as “best” on the basis of marketing copy. A needed future test would compare time to a *reviewed* prototype, defect rate against a fixed specification, correction effort, and user comprehension under controlled conditions. This proposed evaluation design is an inference, not a reported study.

### Common misconceptions

- “The generated app runs, therefore its medical logic is correct.” Running proves only that one execution path worked. The MedCalc-Bench primary study documented errors in rule recall, parameter extraction and arithmetic for language models on medical calculation tasks. [@khandekar2024medcalc]
- “A private notebook or unpublished project contains no data risk.” Sharing, connected storage, and external services alter the boundary. [@google2026colab] [@lovable2026publish]
- “Built-in security scans make a clinical product.” The Lovable guide describes scan coverage and a nonblocking default; clinical validity is outside that claim. [@lovable2026publish]

```keytakeaways
- Tool choice changes the execution and data boundary.
- A working preview demonstrates behavior, not clinical validity.
- Review code, outputs, permissions, and connected data.
- Recheck product features and terms before use.
- Use synthetic inputs until governance approves real data.
```

**Suggested visual:** a four-column comparison table with tool, execution surface, review evidence, and data boundary. The source is the four vendors' official documentation and Google product announcements listed above; label all feature facts “verified 2026-11-08.” A second conceptual diagram can show local notebook/code → cloud app → published URL, with data and approval gates; no numeric data are needed.

## 2. The describe–generate–test–refine loop, with requirements and acceptance checks set by clinicians. [group a]

### Definition and mechanism

The loop is a **proposed clinician–developer process** distilled from the source plan, the Claude Code agentic loop, NIST's secure-software practices, and the FDA's distinction between software verification and validation. It has six explicit artifacts: (1) a one-sentence intended use; (2) structured requirements and prohibited behaviors; (3) generated implementation; (4) test cases with expected results; (5) human review of code, outputs and user interaction; (6) a revision log, repeated until the prototype meets its *prototype* acceptance criteria. This is a process design, not a trial-proven clinical protocol. [@anthropic2026how] [@anthropic2026best] [@nist2022ssdf] [@fda2023software]

Start by describing who uses the tool, when, with which inputs and in what environment. State what the tool must *not* decide. Specify units, allowed ranges, missing-data handling, version of any source rule, and an escalation message for ambiguous inputs. The clinician owns these requirements because the model cannot infer local practice safely from a vague prompt. For software potentially used as a medical device, the FDA's 2023 guidance ties documentation to intended use and risk; its 2026 CDS guidance also shows that intended use and function matter to US classification. The report should present this as a US example and make no Thai-law conclusion. [@fda2023software] [@fda2026cds]

Next, generate a minimal implementation using *synthetic fixtures*. Ask the agent or app builder to show the generated code, formulas, conditions, and dependencies, not just a polished interface. Claude Code's guidance asks for verification criteria (a test, build exit code, linter, or comparable check) and evidence of what ran. Google Colab's FAQ says AI fixes can appear as diffs. Lovable exposes editable code and version history. Each supports inspection, but the exact review pathway differs. [@anthropic2026best] [@google2026colab] [@lovable2026welcome]

Test each requirement against at least one normal and one failure case. For a date scheduler: a valid synthetic date, an invalid date, a blank field, a time-zone boundary, and an already-occupied slot. For a score: correct formula, input units, missing values, and boundary values. Only the former is worked here; authoritative score formulas belong to topic 4. Distinguish **software verification** (“does this implementation meet the written specification?”) from **clinical validation** (“does the intended tool meet the needs and use environment?”). The FDA's device-software guidance is a source for these terms in the US device context. [@fda2023software]

Reviewing with the intended users also matters. The FDA human-factors guidance recommends considering intended users, uses and environments and reducing use errors for medical devices. This supports testing whether a clinician can notice an error, understand a warning, and recover, but it does not establish that a generic prototype meets the guidance. [@fda2026humanfactors]

### Worked synthetic acceptance case

**Synthetic requirement:** “Given a fabricated operative date and a clinician-authored review interval, display a *draft* follow-up date; if either field is absent or the date is invalid, display ‘Needs clinician review’ and do not create an appointment.” Sample fixture: fabricated date `2026-11-01`, interval `7` calendar days, expected draft date `2026-11-08`. The `7` is an invented test input for date arithmetic, **not** a recommended orthopedic follow-up interval. The test record should store requirement ID `R1`, input, expected output, actual output, pass/fail, and reviewer. It should also test an invalid date such as `2026-02-30` and ensure no appointment is made. The check should be run in the actual prototype, and a screenshot or test log retained. These are proposed tests, not observed results of an implemented app.

### Evidence and why the separation matters

Claude Code's vendor guide describes context → action → verification as its mechanism and recommends visible test evidence. NIST SP 800-218 provides a secure-software-development framework, not a guarantee for a single generated app. FDA guidance defines a risk-sensitive documentation path for device software. The three sources are complementary: tool mechanism, general software security, and medical-device-specific evidence. None alone demonstrates that a generated orthopedic prototype is clinically valid. [@anthropic2026how] [@anthropic2026best] [@nist2022ssdf] [@fda2023software]

Khandekar et al. evaluated **1,047 manually reviewed instances spanning 55 medical calculation tasks** (Table 1), and reported a best baseline accuracy of **50.9%** for GPT-4 with one-shot chain-of-thought prompting (Introduction and Table 2). The authors identify incorrect rule knowledge, wrong entity extraction, and arithmetic errors. This is a 2024 benchmark of model calculations under its specified setup, **not** a direct evaluation of Claude Code, Colab, AI Studio, or Lovable in 2026, and not an estimate of their current error rates. It demonstrates why a plausible answer should not replace an authoritative rule plus executable tests. [@khandekar2024medcalc]

### Common misconceptions

- “Passing unit tests means the clinical question is answered.” Tests can encode a wrong requirement; clinical validation asks whether the tool meets the actual intended need. [@fda2023software]
- “A generated test is independent evidence.” If the same model invents both formula and expected value, errors can agree. The clinician should derive expected outcomes from a primary rule and review them before asking the model to implement the tests; this is an inference from the benchmark's error categories and the FDA's verification/validation distinction. [@khandekar2024medcalc] [@fda2023software]
- “One successful demo is sufficient.” Boundary cases, missing data, user interaction, and access controls remain untested. [@nist2022ssdf] [@fda2026humanfactors]

```keytakeaways
- Clinicians define intended use and expected behavior.
- Test expected outputs independently of generated code.
- Separate functional checks from clinical validation.
- Record failures and changes, then retest.
- A benchmark warns about failure modes; it is not a current tool ranking.
```

**Suggested visuals:** (1) requirements → generated code → independent tests → user review → revision, with each arrow labeled by its evidence artifact; conceptual, adapted from Anthropic, NIST and FDA sources. (2) A traceability table for synthetic scheduler requirement `R1` and normal, missing, invalid-date, and occupied-slot tests; values are illustrative, not study data.

## 3. Orthopedic workflow prototypes: pre-operative checklist, rehabilitation countdown, follow-up scheduler, resident quiz, and journal-club generator. [group a]

### Definition and selection mechanism

These five ideas come from the user-approved source plan. They are **candidate prototypes**, not products or interventions with demonstrated benefit. A useful selection method is to ask (1) who is the intended user, (2) what source controls the content, (3) whether the output informs education, administration, or a patient-care decision, (4) what could go wrong, and (5) who signs off before a real action. This proposed matrix is consistent with the AHRQ implementation guide's project definition, setting, data, build, evaluation and monitoring stages, and with the FDA's focus on software function and intended use. [@ahrq2012cds] [@fda2026cds]

| Candidate | Narrow synthetic prototype question | Review point | Principal failure to test |
| --- | --- | --- | --- |
| Pre-operative checklist | Can the interface present a clinician-approved list and require explicit confirmation of each item? | Surgeon and perioperative team review local content before any real use. | Missing laterality, stale version, or checkbox completion without actual verification. |
| Rehabilitation countdown | Can a page display milestones from a clinician-authored example protocol? | Treating team checks wording and interval before sharing. | An incorrect schedule appears as personalized advice. |
| Follow-up scheduler | Can a draft date be calculated from synthetic calendar rules? | Clinic staff approve before booking or messaging. | Wrong time zone, invalid date, double booking, or premature message. |
| Resident quiz | Can a question bank show the answer, reference, and correction pathway? | Faculty review every item before teaching. | Incorrect answer key or untraceable educational claim. |
| Journal-club generator | Can a selected paper's metadata and predefined appraisal questions be arranged into an agenda? | Presenter checks the original paper and conclusions. | Hallucinated citation, sample size or result. |

The table is a **design proposal** derived from the source plan, not measured outcomes. A prototype for a checklist or rehabilitation schedule may affect care if shared with patients or staff, so the intended use and exposure path matter more than its visual simplicity. The US FDA CDS guidance distinguishes non-device from device functions using statutory criteria and examples; this report should not assign a device category to these hypothetical examples without a fully specified function, setting and jurisdiction. [@fda2026cds]

### Pre-operative checklist: evidence and limit

The WHO surgical safety checklist implementation manual says successful rollout depends on staff engagement, leadership, education, multidisciplinary participation, coaching, ongoing feedback and local adaptation. That is evidence that the checklist is a *team process*, not just a screen of boxes. The manual is global surgical guidance and is not a validation of an AI-generated orthopedic checklist. An orthopedic prototype can display a synthetic or locally approved checklist structure and exercise the interaction, but the content must come from the institution's approved process and be checked by the perioperative team. [@who2009checklist]

### Workflow and clinical decision support context

AHRQ's 2012 implementation manual, based on a primary-care EHR implementation, walks through organizational preparation, project definition, setting, dataset, CDS feature, implementation, evaluation and monitoring. Its setting is **primary care**, not orthopedics, and the page is not a controlled comparison of AI prototyping platforms. The report can use it to structure a handoff and evaluation plan, while stating the transfer to orthopedics is an inference. [@ahrq2012cds]

The AAOS's current PROMs implementation resources emphasize staffing, workflow, reporting and point-of-care use. Although PROM scoring belongs to topic 4, this official orthopedic source supports the broader point that a data-entry screen has workflow and implementation consequences. It does not prove any of the five proposed prototypes improves outcomes. [@aaos2026proms]

For educational prototypes, no original orthopedic trial of a “resident quiz application” or “journal-club generator” was verified in this group. The safe report treatment is a synthetic demonstration of citation and answer checking, not a claimed educational benefit. The working example can use a fabricated article title and dummy figures to test layout, then require a faculty reviewer to replace them with an actual selected paper before use. This is a design proposal, not sourced efficacy evidence.

### Worked synthetic example

Prototype a pre-operative checklist *interaction* with fake case `ORTHO-DEMO-01`. The list contains neutral labels “patient identifier checked,” “site/laterality confirmed,” and “document version checked,” each set to `unknown` until a human changes it. An incomplete item prevents the prototype from showing “ready.” The data are fictitious; the interaction tests whether a missing confirmation is visible and recoverable. WHO checklist guidance supports the importance of real team verification, but the exact prototype logic is an illustrative design choice and must not be presented as WHO's prescribed software specification. [@who2009checklist]

### Common misconceptions

- “Administrative” always means low clinical risk. A scheduler or follow-up message can alter patient behavior even if it contains no diagnosis. This is a risk inference from intended use, not a legal classification. [@fda2026cds]
- A checklist is complete when the screen shows green ticks. WHO's manual describes implementation as a multidisciplinary process requiring feedback and adaptation. [@who2009checklist]
- A generated quiz or journal-club agenda is sourced merely because it looks academic. The original paper, guideline and answer key still require faculty review; this is an application of the evidence-first principle in the source plan.

```keytakeaways
- Select prototypes by intended use and consequence of error.
- Keep synthetic demonstrations separate from patient workflows.
- A checklist is a team process, not just an interface.
- Require human review before booking, teaching, or sharing.
- Do not claim outcomes without a study of the actual prototype.
```

**Suggested visuals:** (1) Candidate-by-risk matrix based on the table above; it is conceptual and contains no measured risk values. (2) A checklist flow chart: unknown → human confirmation → reviewed status, with a branch for incomplete items. (3) A one-page use-case card for the synthetic scheduler specifying owner, data, expected output, errors, and approval; adapted conceptually from AHRQ's implementation stages.

# Level 5 PROTOTYPE — Group b research notes

Scope: topics 4–6 of the approved outline. Audience: orthopedic surgeons and other technical readers new to AI-assisted prototyping. Current policy, standard, and tool pages accessed **2026-11-08**. Examples use fabricated data and no patient records. FDA sources illustrate **United States** policy; IMDRF is international guidance, not a regulation adopted automatically in Thailand.

## 4. Calculation and research prototypes: clinical scores, PROM scoring, risk screening, CRFs, and research dashboards. [group b]

### Definitions, source selection, and mechanism

A clinical score or patient-reported outcome measure (PROM) is an **instrument with a specified construct, population, version, items, scoring rule, and interpretation**. An app that captures responses is a separate implementation. Validation of the original instrument does not validate a newly generated form or calculator. The AAOS lists different preferred PROMs by orthopedic subspecialty; for example, its current table lists KOOS, JR for total knee arthroplasty and PROMIS Physical Function CAT among foot-and-ankle measures. These are recommendations for choosing measures, not approval of any AI-built scoring app. [@aaos2026preferred]

Lyman et al.'s original KOOS, JR paper derived and validated a seven-item short form in the knee arthroplasty context. Its Methods report a retrospective cohort of **2,291 patients** with pre-operative and two-year post-operative PROMs, and the paper reports external validation using the FORCE-TJR registry. The finding is about the instrument and its study population; it does **not** establish that a new prototype implements the items or scoring correctly, or that a different patient population has identical measurement properties. The authors also discuss limitations of derivation at one tertiary center. [@lyman2016koosjr]

The authoritative scoring chain for a PROM prototype is: select the exact measure and version → confirm permission to administer it → collect the right responses → apply version-specific missing-data rules → transform raw response data with the official table or service → display the output with its proper label and uncertainty → decide whether and how a clinician may use it. HealthMeasures' 2023 Physical Function manual specifies different versions and scoring paths; its current licensing page says licensing depends on measure and administration platform. HealthMeasures' interpretation guide explains that T-scores depend on a reference population and score direction depends on the domain. The report should therefore avoid copying items into an app, claiming a blanket license, or treating a T-score as a treatment threshold by itself. [@healthmeasures2023pf] [@healthmeasures2026license] [@healthmeasures2026interpret]

The source plan also proposes clinical scores and risk-screening prototypes. Those require an identified instrument, derivation and validation studies, calculation specification, and intended-use statement before any formula is coded. Its “Sepsis Score” label is ambiguous: it does not name a specific instrument, version, or population. Leave the formula and thresholds out unless a clinician selects an authoritative one. An AI-generated risk model is a distinct research object; TRIPOD+AI is a reporting guideline for studies developing or evaluating prediction models, **not** proof that a model is clinically valid. [@collins2024tripod] [@fda2026cds]

### Worked, source-traceable scoring example

For the adult **PROMIS Physical Function 4a short form v2.0**, the HealthMeasures manual explicitly states that a raw score of **10** maps to a **T-score of 34.4** with **standard error 2.3** (page 13, referring to Appendix 1); it gives a corresponding 95% interval of **29.9–38.9**. This is a published manual example, not an observed patient result or an inference from a different instrument. A demonstration app may test whether its lookup of the *versioned table* returns those values for the known fixture. The app should refuse to score an incomplete short form under a table requiring all items and route missing responses to the prescribed scoring service or a “cannot score” state, rather than silently treating blanks as zero. The manual discusses missing data and score direction. [@healthmeasures2023pf]

A reproducible test record would state: source document/version/date; synthetic raw input; exact expected T-score and standard error from the manual; implementation output; pass/fail; and reviewer. No clinical cutoff or treatment recommendation follows from this example. It does not assess whether the instrument is appropriate for a particular orthopedic service; that requires measure selection and local clinical judgment. [@healthmeasures2023pf] [@aaos2026preferred]

### CRFs and dashboards

A case report form (CRF) is a structured data-collection interface for a specified study. CDISC's CDASH model addresses variable organization, naming and attributes to support data collection and traceability; CDISC ODM v2.0 is an exchange/archival model that includes clinical data and metadata, administrative, reference and audit information. The original REDCap paper describes a metadata-driven research data-capture architecture and workflow. Together they support a design in which each field has a definition, unit, allowed values, source, visit, missingness code, and audit provenance, rather than a form generated solely from a narrative prompt. They do not imply that every local study must use CDISC or REDCap. [@cdisc2026cdash] [@cdisc2026odm] [@harris2009redcap]

For a synthetic knee arthroplasty CRF, the proposed field dictionary might contain `visit_date` (ISO date), `side` (left/right), `measure_version` (string), `raw_score` (integer or missing), and `score_status` (calculated/not calculable). These field names are **illustrative**, not CDISC variables or a clinical dataset. A dashboard should aggregate only defined eligible records, show denominator and missingness, and link each derived number back to data and transformation version. That is a design inference from CDISC traceability and ODM audit metadata, not a demonstrated dashboard outcome. [@cdisc2026cdash] [@cdisc2026odm]

### Why this matters; trade-offs and misconceptions

The 2024 MedCalc-Bench study assembled **1,047** manually reviewed cases over **55** medical calculation tasks and found failure modes in rule recall, variable extraction and arithmetic; it reported **50.9%** best baseline accuracy for GPT-4 with one-shot chain-of-thought under that study's Table 2 setup. That is *not* the error rate of current AI coding tools or orthopedic PROM apps. It does show why a clinician should supply a versioned rule and independent expected outcomes instead of asking a model to invent both formula and test. [@khandekar2024medcalc]

- Misconception: “The paper validated the score, so the generated app is validated.” The implementation can mis-handle version, reverse-score an item, omit missing-data logic, or report a wrong unit; software verification and clinical validation remain separate. [@lyman2016koosjr] [@healthmeasures2023pf] [@imdrf2017clinical]
- Misconception: “A dashboard percentage is self-explanatory.” Its eligibility rule, denominator, missingness, visit window, and measure version determine what it means. [@cdisc2026cdash] [@cdisc2026odm]
- Misconception: “A risk score is just arithmetic.” Selection of a predictor model and its intended population requires evidence beyond code execution and clear reporting. [@collins2024tripod] [@imdrf2017clinical]

```keytakeaways
- Choose the exact instrument and version before coding.
- Test a score against the authoritative scoring table.
- Missing answers require an explicit scoring rule.
- Instrument validity does not validate a new app.
- CRF fields need provenance, units, and missingness codes.
```

**Suggested visuals:** (1) source-to-output traceability table: measure/version → response rule → transformation → output → test, using the HealthMeasures manual's 10 → 34.4 and 2.3 example, explicitly labeled “manual fixture, no patient.” (2) CRF-to-dashboard lineage diagram showing variable dictionary, source record, transformation, denominator and displayed value; conceptual adaptation from CDISC CDASH/ODM, no fabricated performance data. (3) comparison table of fixed score, research risk model and dashboard, showing distinct evidence requirements.

## 5. Prototype verification: formulas, logic, edge cases, security, usability, clinical validity, and error handling. [group b]

### Layers of evidence

**Verification** asks whether software meets its specified requirements; **validation** asks whether the built system fulfills intended use and user needs. The FDA's 2023 device-software guidance documents this distinction for US device software and recommends risk-sensitive documentation. IMDRF's 2017 SaMD framework further separates (1) valid clinical association, (2) analytical/technical validation and (3) clinical validation for intended use in the target population. IMDRF explicitly states its principles are **not regulations** and must be adopted in jurisdiction-specific frameworks. [@fda2023software] [@imdrf2017clinical]

A prototype can pass one layer and fail another. A PROM lookup may match the official table but use a measure outside its intended population. A date scheduler may calculate correctly but present ambiguous reminders. A risk screen may discriminate in a retrospective dataset but lack evidence of clinical benefit in a live workflow. These are conceptual failure cases derived from the evidence-layer distinctions, not observed results of a particular prototype. [@imdrf2017clinical] [@fda2026humanfactors] [@collins2024tripod]

### Test design and mechanisms

For **formula/logic**, derive expected values from the source specification and prepare normal, boundary, impossible, missing and mixed-unit cases. Record exact source table, formula revision and implementation commit. The PROMIS manual's raw 10 → T 34.4 example is one fixed fixture; it cannot cover all boundaries. The MedCalc-Bench error analysis supports explicitly testing rule selection, attribute extraction and arithmetic as distinct stages. [@healthmeasures2023pf] [@khandekar2024medcalc]

For **error handling**, test malformed dates, duplicate appointments, unavailable external services, contradictory responses and incomplete forms. The minimum safe prototype behavior is a conspicuous “cannot compute/needs review” state that does not silently invent or coerce a value. This is a proposed acceptance criterion, not a named requirement in a clinical regulation. [@fda2023software] [@imdrf2017clinical]

For **security**, map data flows and permissions, then check input handling, access control, logging, dependencies and recovery. NIST SP 800-218's Secure Software Development Framework is a general set of recommended practices that can be integrated into development. FDA's current **February 2026** cybersecurity guidance addresses design, labeling and premarket documentation for US medical devices with cybersecurity risk; it superseded the 2025 guidance. Applying either to a prototype is a proportional engineering choice, not proof of compliance. [@nist2022ssdf] [@fda2026cyber]

For **usability**, observe representative intended users performing representative tasks and misusing the interface, then record task failures and understandability of warnings. FDA's August 2026 human-factors guidance focuses on intended users, uses and environments and on reducing use-related harm; its May 2026 companion guidance provides a risk-based framework for human-factors information in US device marketing submissions. W3C WCAG 2.2 offers testable web-accessibility criteria, but conformance to web standards alone is not clinical usability validation. [@fda2026humanfactors] [@fda2026hfinformation] [@w3c2024wcag]

For **clinical validity**, IMDRF's valid association/analytical/clinical framework is the organizing lens. If a risk prediction model is created, TRIPOD+AI describes transparent reporting of development and evaluation; its checklist does not itself prescribe or certify a successful study. A live-use evaluation additionally asks whether clinicians understand and use the output as intended, whether harms occur, and whether workflow improves in the target setting. No such evaluation exists for the synthetic examples here. [@imdrf2017clinical] [@collins2024tripod]

### Worked verification matrix

The table is a **proposed test plan** for the synthetic PROM lookup, not completed testing.

| Layer | Test fixture or observation | Expected evidence |
| --- | --- | --- |
| Source/version | Adult PROMIS Physical Function 4a v2.0 selected | Version and manual page recorded. [@healthmeasures2023pf] |
| Formula/lookup | Official manual raw-score fixture 10 | T-score 34.4 and SE 2.3, per page 13. [@healthmeasures2023pf] |
| Missing data | One response absent | Do not use complete-case lookup table; follow official scoring path or do not score. [@healthmeasures2023pf] |
| Interface | User sees score, version and uncertainty | Observe representative users; record misinterpretations. [@fda2026humanfactors] |
| Security | Anonymous test account attempts unauthorized access | Denial and audit event; no claim of full security from one test. [@nist2022ssdf] |
| Clinical validity | Intended population and action examined | Evidence of association, technical performance and clinical use separately. [@imdrf2017clinical] |

### Evidence and limits

The original KOOS, JR paper is an example of *instrument* derivation and validation, not software validation. IMDRF and FDA documents provide evaluation frameworks; they do not certify a prototype. TRIPOD+AI is a reporting standard; a complete checklist can make a study easier to judge but cannot transform weak data into strong evidence. W3C accessibility criteria likewise cover web accessibility, not diagnostic accuracy. These distinctions should be explicit in the report. [@lyman2016koosjr] [@imdrf2017clinical] [@collins2024tripod] [@w3c2024wcag]

```keytakeaways
- Test formulas against independent, versioned source values.
- A correct calculation can still serve the wrong clinical use.
- Test missing inputs, errors, access, and recovery.
- Observe intended users; record use errors.
- Clinical validity needs target-population evidence.
```

**Suggested visuals:** (1) nested evidence ladder: source rule → verification → usability → clinical association → analytical validation → clinical validation, adapted conceptually from FDA and IMDRF. (2) failure-mode/test matrix with the synthetic PROM fixture and no fabricated rates. (3) boundary diagram showing security and accessibility as cross-cutting rather than replacements for clinical evaluation.

## 6. Handoff from prototype to a clinical product with IT and software engineering review. [group b]

### Definition and mechanism

The handoff is a **decision package**, not a claim that a prototype is ready for patients. It should describe intended use, users, clinical setting, input/output definitions, source rules and licenses, code/dependency versions, architecture/data flows, test results, known failures, risk register, user-study findings, maintenance plan and unresolved decisions. The package gives engineering, IT/security, clinical leaders, and research/governance reviewers concrete material to examine. NIST SSDF provides general software-development practices; IMDRF's 2015 SaMD quality-management document maps software engineering activities to medical-device QMS concepts, and its 2017 document requires clinical-evaluation evidence if the product is SaMD. These are frameworks, not automatic approvals. [@nist2022ssdf] [@imdrf2015qms] [@imdrf2017clinical]

For **clinical content ownership**, the orthopedic team identifies the question, approved source, population and action limits; IT and engineers specify hosting, access, integration, versioning, tests, incident response and support; governance/research teams assess data permission, study design and oversight. This division is a proposed workflow synthesized from the source plan and the cited frameworks. It should be revised to match an actual institution, which has not been named. [@imdrf2015qms] [@who2021ethics] [@fda2023software]

For **regulatory triage**, describe the full intended software function before asking whether it is a regulated device or clinical decision support. The US FDA's January 2026 CDS guidance gives examples and statutory non-device criteria, while its 2023 device-software guidance describes documentation for software functions that are devices. The FDA's 2025 AI lifecycle document is still **draft and not for implementation** as of the 2026-11-08 fetch; it must not be presented as a binding or final requirement. The FDA's August 2025 predetermined change control plan (PCCP) guidance is final for AI-enabled devices and concerns planned, validated modifications in a marketing submission; it is not a generic requirement for every prototype. No Thai classification follows from any of these US documents. [@fda2026cds] [@fda2023software] [@fda2025aidraft] [@fda2025pccp]

For **data and security handoff**, list every data source, whether identifiable data are involved, access roles, external services, retention/deletion needs, logging and incident owners. FDA's current 2026 cybersecurity guidance addresses device software with cyber risk, and WHO's 2021 AI-for-health guidance frames accountability and human-rights considerations across health AI. A synthetic demo can document anticipated flows, but actual patient data cannot be assumed authorized by this report. [@fda2026cyber] [@who2021ethics]

For **usability and operational monitoring**, include observed task errors, communication of uncertainty, accessibility checks, failure recovery, change control, and plans to detect drift in live use if eventually deployed. FDA's human-factors and human-factors-information guidances are US-device examples. NIST AI RMF 1.0 is voluntary and use-case agnostic; it supports explicit risk governance, mapping, measurement and management but does not itself certify clinical performance. W3C WCAG 2.2 can guide accessible web-interface acceptance tests. [@fda2026humanfactors] [@fda2026hfinformation] [@tabassi2023airmf] [@w3c2024wcag]

### Worked synthetic handoff package

Suppose the fabricated follow-up scheduler from topic 2 is considered for real workflow. The handoff should include: “draft dates only, no automatic patient message”; a date/holiday rule and test fixtures; a diagram of who can see or change appointments; code revision and dependencies; threat model; user-test observations; an explicit list of unresolved questions about hospital scheduling interfaces and data permissions; and a stop condition if date, timezone or patient identity is uncertain. That package is **illustrative**. It does not demonstrate that the tool is clinically safe or that any institution will approve it. Its structure is inferred from NIST, FDA and IMDRF guidance. [@nist2022ssdf] [@fda2023software] [@imdrf2015qms]

### Evidence and caveats

IMDRF's clinical-evaluation document says its converged principles are not regulations and calls for valid clinical association, analytical validation, and clinical validation. The source plan's phrase “Prototype ≠ Clinical Product” aligns with this distinction but cannot by itself determine the exact path for an actual tool. The US FDA guidance pages are current as fetched 2026-11-08, but any later regulatory change must be checked before publication or deployment. [@imdrf2017clinical] [@fda2026cds]

- Misconception: “Handing over source code is enough.” Without intended use, tests, dependencies, data flows, owner and risk log, reviewers cannot reproduce or evaluate the prototype. This is a process inference from NIST/IMDRF/FDA documentation. [@nist2022ssdf] [@imdrf2015qms] [@fda2023software]
- Misconception: “A vendor's ability to publish equals institutional permission.” Publishing is a technical operation; local governance and clinical review remain separate. [@who2021ethics] [@fda2026cds]
- Misconception: “A draft FDA document is a current legal requirement.” The 2025 AI lifecycle guidance is explicitly draft and not for implementation. [@fda2025aidraft]

```keytakeaways
- Handoff a decision package, not only code.
- State intended use, data flow, tests, and unresolved risks.
- Engineering and clinical teams own different evidence.
- US guidance does not determine Thai classification.
- Publication and patient use require separate review.
```

**Suggested visuals:** (1) handoff checklist table keyed to owner/evidence/open decision, adapted from NIST/IMDRF/FDA. (2) prototype → evaluation → governance decision → controlled product flow, with a branch to stop or revise. (3) jurisdiction/status table: IMDRF nonbinding principles, FDA final guidance, FDA draft guidance, local Thai/institutional decision still needed. Avoid color alone for status; W3C accessibility principles support redundant labels. [@w3c2024wcag]

## Open questions / UNVERIFIED claims

### Group a
- The direct `ai.google.dev` Build mode documentation and Gemini API terms returned an unsupported content type to the research browser. Google-authored blog articles confirm the broad 2026 AI Studio build capabilities, but exact current data-processing, account, and deployment terms must be re-fetched by the validator or left out.
- No comparative primary study of the four named tools creating orthopedic prototypes was found in this research group; do not rank them for speed, correctness, security or suitability.
- No controlled orthopedic outcome evidence was verified for the specific rehabilitation countdown, follow-up scheduler, resident quiz, or journal-club generator examples. Do not imply effectiveness.
- The source plan does not identify a hospital, approved workflow, or institution-specific data-use policy. Do not infer institutional authorization.
- FDA sources are US guidance; Thai device classification, PDPA obligations and local review pathways are unresolved in this group and must not be inferred from FDA documents.

### Group b
- The source plan's “Sepsis Score” does not name a specific score, source paper, version or target population. No formula or threshold should be included until the user or an orthopedic clinical lead selects one.
- No actual hospital, IT environment, ethics board, data-protection policy, or deployment jurisdiction was specified. The handoff path and Thai regulatory classification remain unresolved.
- No clinical-validity study of any particular AI-generated orthopedic calculator, PROM app, CRF, dashboard or scheduler was supplied or found for this report. The cited instrument-validation study cannot be repurposed as software validation.
- HealthMeasures licensing and product policies are time-sensitive. The current page was checked 2026-11-08, but permissions for a specific instrument, translation, administration mode or institution must be verified for the actual implementation.
- The DECIDE-AI early-stage evaluation paper was discoverable by search but its primary full text could not be opened in this research browser; it is not used as evidence in these notes.
