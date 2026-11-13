# Level 3 research notes — Group B

Sources opened or checked 2026-11-08. The running postoperative rehabilitation example is entirely **synthetic**; its sample sizes and effects are illustrations, not findings or treatment advice. Current product features are dated to access.

## Evidence synthesis and research gaps

### Definition and unit of evidence

Evidence synthesis is a planned comparison of studies addressing a defined question, with explicit eligibility, extraction, bias appraisal, and an explanation of why results do or do not agree. A literature matrix is a structured extraction aid, not by itself a systematic review. The unit of interest is a *study*: one trial may have a protocol, registry entry, conference abstract, and final paper, which should not become four independent rows. Cochrane Chapter 5 explicitly requires linking multiple reports of one study and preplanning the data needed for tables and analyses [@cochrane2024collecting]. PRISMA 2020 specifies transparent reporting of identification, selection, data items, bias assessment, syntheses, and certainty; it cannot retrospectively make an incomplete search systematic [@page2021prisma].

### Reproducible matrix: steps and fields

1. Freeze the question, eligibility rules, source databases, search date, and screening decisions before interpreting the apparent gap. Record trial registrations and multiple reports under one study ID [@cochrane2024collecting; @page2021prisma].
2. Pilot a form with study ID and citation; design; setting; inclusion/exclusion; baseline population; intervention dose/timing/adherence; comparator and cointerventions; outcome definition/instrument; measurement times; analyzed denominator; effect estimate with interval; missing data; limitations; funding; relevance to the local question; and page/table/figure location for each value. Cochrane's Table 5.3.a and §§5.3–5.4 support this schema [@cochrane2024collecting].
3. Distinguish *not measured*, *measured but unreported*, *unavailable*, and *not applicable*. These categories imply different gaps; a blank cell is not evidence that no study exists. Duplicate extraction is recommended for critical outcomes, with disagreements resolved against the paper or trial record [@cochrane2024collecting].
4. Compare clinical diversity (patients, rehabilitation components, comparators, outcome instruments and times), methodological diversity (randomization and attrition), and numerical results. A shared outcome label is insufficient if definitions or time points differ. Do not pool estimates without a clinically meaningful common contrast; Cochrane's Chapter 10 notes this principle, but its current online version is dated **November 2026**, after the brief's 2026-11-08 date, so this specific version should not be cited as a contemporaneous authority [@cochrane2024collecting].
5. Assess risk of bias separately from completeness of reporting. RoB 2 is for randomized trial results, with domains including randomization, deviations, missing outcomes, measurement, and selected reporting [@sterne2019rob2]. A reporting checklist is not a bias instrument [@equator2026strobe].
6. Form a gap statement with population/intervention/comparator/outcome/setting/time and the reason: no or imprecise evidence, biased evidence, inconsistent evidence, or evidence addressing the wrong question. Robinson et al. developed and pilot-tested this PICOS plus reason framework; in their survey, 4 evidence practice centers (33%) and 3 other organizations (8%) reported an explicit gap framework (abstract, Results) [@robinson2011gaps]. The subsequent AHRQ evaluation applied it to 50 reviews, finding approximately 600 distinct gaps, and reported unresolved choices about combining comparisons and retrospectively applying the framework (Executive Summary, Results) [@ahrq2013gaps].
7. Validate the candidate gap with an updated conventional search, citation checking, registries/ongoing work, and clinician and methods review. An AI summary or unfilled notebook cell merely proposes the gap [@robinson2011gaps; @page2021prisma].

### Worked synthetic matrix

Question: after a hypothetical common orthopedic procedure, does structured, supervised rehabilitation versus a home program improve patient-reported function at 12 months? Three **invented** study rows illustrate the distinction between evidence quantity and suitability:

| Study ID | Design / population | Program contrast | Outcome and time | Invented result | Main limitation | Gap interpretation |
|---|---|---|---|---|---|---|
| S1 | Randomized; 80 adults | Supervised vs home | Function scale, 3 months | Mean difference +4 points (95% CI −2 to +10) | No 12-month measure | Short follow-up, imprecise effect |
| S2 | Retrospective cohort; 240 adults | Supervised vs home | Function scale, 12 months | Adjusted difference +7 points (95% CI +1 to +13) | Baseline severity may confound referral | A longer-term association, not a causal answer |
| S3 | Randomized; 60 adults | Supervised vs home | Return to activity, 12 months | 31/30 vs 24/30, intentionally **invalid** numerator | Deliberate extraction error | A plausibility check must reject this row before synthesis |

The S3 impossible 31/30 cell is a deliberate quality-control trigger: verify denominator, arm, and outcome against the article and correction history. The table's numbers are invented, so do not put them in a clinical results figure. A defensible *provisional* gap is: little directly comparable, low-bias 12-month function evidence for this exact population and program contrast. The matrix alone cannot establish that claim.

### Gemini Notebook and AI extraction: capability versus evidence

As of **2026-11-08**, Google's Gemini Notebook help says users can select source documents for chat; citations link to source passages, and note sources can also be cited. Its source page says web, PDF, document, CSV, and other types can be uploaded; selection controls affect chat, and generated outputs are not automatically updated when a source changes [@google2026notebooksources; @google2026notebooknotes; @google2026notebookchat]. These are product capabilities, not evidence of complete retrieval, exact extraction, or valid gap detection. A note that includes an AI interpretation may itself become a cited source, so a citation chip can point to a *secondary note* rather than the original article [@google2026notebooknotes]. Log which source set was active and verify original PDF pages, tables, denominators, intervals, and outcome times. Google's help also warns that its newer agentic functions are experimental and outputs should be checked [@google2026notebookchat].

Two original extraction evaluations illustrate why. Konet et al. tested Claude 2 and GPT-4 (with AskYourPDF) on prespecified fields from **10 articles** in a prior review: the article's Results and Table 2 report 151/157 correct for Claude 2 and 108/157 for the GPT-4/plugin pipeline; with selected text supplied directly, accuracy rose to 98.7% and 100%, respectively. The PDF parser was a substantial failure source; the tiny, narrow test did not establish performance for orthopedic papers or Gemini Notebook [@konet2024extraction]. Mahmoudi et al. used 60 human-coded elements from COVID-19 modeling studies and 420 model queries across seven prompt iterations: the abstract's Methods and Results say the final prompt extracted 43/60 (71.7%), with explicit study settings 28/30 versus subjective behavioral components 15/30 [@mahmoudi2025extraction]. These studies are not contradictory in a simple model ranking: they tested different tasks, source formats, prompts, and gold standards. They support field-level validation, especially for interpretive entries.

### Misconceptions, trade-offs, and applied angle

- “No paper in my notebook” means only that the notebook lacks a retrieved source; the broader evidence base may contain studies [@page2021prisma].
- “Two papers disagree” does not imply a true biological conflict until outcome timing, intervention fidelity, populations, effects and intervals, and bias are checked [@cochrane2024collecting; @sterne2019rob2].
- “A citation chip proves the answer” fails when a note is cited, a PDF was parsed incorrectly, or the cited passage does not support the cell [@google2026notebooknotes; @konet2024extraction].
- Automation can shorten extraction but adds parsing, version, and audit burdens. For an orthopedic team, a surgeon checks clinical equivalence and outcomes, a librarian checks retrieval, and a methodologist checks bias and gap reasoning; these are proposed role assignments, not a measured productivity result.

```keytakeaways
- Treat each study, not each paper, as one matrix row.
- Record source location and uncertainty for every extracted field.
- Compare clinical relevance and bias before numerical pooling.
- Verify AI-filled cells against original results tables.
- Classify a gap and confirm it with an updated search.
```

**Suggested visuals.** (1) Synthetic literature matrix with the S1–S3 rows and the deliberately invalid 31/30 value; source: this worked illustration, schema grounded in Cochrane Chapter 5 [@cochrane2024collecting]. (2) Gap-validation decision tree: candidate empty/mismatched cell → search audit → study/report deduplication → bias/precision/consistency/relevance classification → expert review → provisional gap; source: Robinson framework and AHRQ evaluation [@robinson2011gaps; @ahrq2013gaps]. (3) AI extraction trace: original article passage → PDF parser → proposed cell → independent correction log, showing the failure mode measured by Konet and Mahmoudi [@konet2024extraction; @mahmoudi2025extraction].

## Study design, data collection, and analysis

### Define the estimand and choose a design

Study design connects the answerable question to an observable comparison. For the same synthetic rehabilitation question, first specify eligible patients, start of follow-up, treatment strategies, outcome scale and time, and whether the target is effect of *assignment* or *receipt/adherence*. Then ask whether randomization is ethical and feasible, whether a prospective cohort with adequate baseline covariates is possible, or whether existing records can only support an association. Hernán and Robins' target-trial framework makes these design components explicit when observational data are used for causal questions; it does not create randomization or repair unmeasured confounding [@hernan2016target]. A diagnostic accuracy question instead requires an index test, reference standard, intended clinical pathway, and sensitivity/specificity or other prespecified accuracy metrics; STARD 2015 reports such studies [@bossuyt2015stard].

Distinguish *methodological design* from *reporting*: the EQUATOR Network explicitly says reporting guidelines do not make design choices or appraise quality [@equator2026strobe]. For manuscripts, STROBE covers cohort, case-control and cross-sectional studies [@vonelm2007strobe]; SPIRIT 2025 covers randomized trial protocols (34 minimum items, Table 1), CONSORT 2025 randomized trial reports (30 items and flow diagram), and STARD 2015 diagnostic accuracy reports [@chan2025spirit; @hopewell2025consort; @bossuyt2015stard]. Their use during planning can reveal omitted information, but a checked box does not validate recruitment or analysis.

### Data dictionary, provenance, and analysis plan: step by step

1. Write an estimand and protocol before extracting data: eligibility, time zero, assignment/strategy, comparator, primary and secondary outcomes, horizons, site, and analysis population. SPIRIT 2025 Table 1 asks for trial outcomes, time points, sample size, data collection, retention, missing-data approach, and analysis plans; adapt relevant ideas to the design, not the whole randomized-trial checklist [@chan2025spirit].
2. Create a dictionary with variable name, construct, instrument, unit, valid range, coding/missing codes, source system and form, observation time, derivation, and owner. Example: `function_12m` is a named patient-reported score at 365 days with a prespecified window; `rehab_group` is *assigned* or *received* and must not silently switch meaning. NIH's DMS policy gives a funding-specific example of documenting scientific data and metadata for reuse; it applies to NIH-funded or conducted research, not universally to this orthopedic project [@nih2020dms].
3. Record a provenance chain: permission/IRB status → approved source/record version → extraction date/operator → raw field → derivation code/version → cleaned table → model output → manuscript table. Keep a correction log and access controls appropriate to the institution. This is a proposed workflow based on reproducibility and data-management principles; the NIH policy is not evidence that any local hospital implements it [@nih2020dms].
4. Prespecify confounders using clinical reasoning, not a model's post hoc significance suggestions. In a nonrandomized comparison, baseline severity, comorbidity, referral route and access may influence both treatment and outcomes. Record which are measured, when measured, and why adjustment is justified. Temporal order matters: a variable created after program assignment may be a mediator or collider rather than a baseline confounder [@hernan2016target].
5. Specify missingness by variable, arm, time, and reason. Plan retention and sensitivity analyses; do not assume that complete-case results are unbiased. CONSORT 2025 Item 21c requires reporting how missing data were handled; SPIRIT 2025 requires a prospective plan. FDA/ICH E9(R1) guidance additionally separates the treatment effect of interest (estimand) from methods and sensitivity analyses in clinical trials; its regulatory context is narrower than a generic observational project [@chan2025spirit; @hopewell2025consort; @fda2021estimands].
6. Freeze an analysis plan: primary contrast, effect scale, baseline adjustment, site effects, missing-data method, multiplicity policy, model diagnostics, subgroup definitions, and sensitivity analyses. Run code on a small synthetic dataset where expected counts and estimates can be calculated by hand; independent statistician review and blinded validation follow. An LLM may draft pseudocode, a dictionary, or test cases, but it cannot define the clinically relevant estimand by itself [@chan2025spirit; @hernan2016target].

### Worked synthetic study plan and hand check

Assume a hypothetical randomized study of 100 eligible adults (50 assigned to each rehabilitation strategy). The primary endpoint is a 12-month function score. Suppose 42/50 and 40/50 have observed scores. The observed-score completeness is **84%** and **80%**, respectively; the missing fractions are **16%** and **20%**. Those four percentages are arithmetic on invented counts, not observed study results. A generated script that labels 42/50 as 42% or silently analyzes only 82 participants without a missing-data report fails a basic unit test. If the aim is effect of assignment, retain participants in the randomized groups in the analysis definition and state how missing outcomes will be handled; do not recode people based on adherence without an explicit secondary estimand. This follows the clarity sought by SPIRIT/CONSORT and ICH E9(R1), with clinical-statistical review required for the actual model [@chan2025spirit; @hopewell2025consort; @fda2021estimands].

For a hypothetical registry cohort, introduce `severity_0`, `age_0`, and `site_0` as baseline candidate confounders. A table with 60% severe cases in supervised therapy versus 30% in home care (invented) signals selection differences; an unadjusted outcome contrast cannot be read as a treatment effect. An AI-suggested adjustment set needs a causal diagram and review for variables measured after assignment [@hernan2016target].

### Where AI assistance fits and where evidence stops

AI can produce draft protocol headings, explain a variable dictionary, propose data-quality assertions (`0 ≤ score ≤ scale maximum`; `visit_date ≥ procedure_date`; valid assigned arm), and produce analysis code for human testing. These are **proposed use cases**, not established improvements in orthopedic research. Konet et al.'s 10-article extraction experiment found 151/157 correct fields for one model and 108/157 for a model-plus-PDF-plugin pipeline, showing the importance of parsing and human checking [@konet2024extraction]. Mahmoudi et al.'s 60-element test showed poorer performance on subjective than explicit elements, a warning for coding nuanced endpoints and confounders [@mahmoudi2025extraction]. Neither paper validates protocol drafting or statistical code. Claims that any LLM autonomously makes correct study-design, missing-data, or statistical decisions remain unverified here.

As of **2026-11-08**, Obsidian's official backlinks documentation describes links among notes and linked/unlinked mentions [@obsidian2026backlinks]. It supports literature notes that connect clinical concepts, studies, and hypotheses. That documentation does **not** establish validation for regulated patient data capture, audit-trail quality, statistical analysis, or an electronic clinical record. Use an institution-approved data system for study records; Obsidian is a note-organizing aid unless independent evidence and local governance establish another use. This is a boundary on the evidence found, not a claim that all possible configurations of Obsidian are incapable of these tasks.

### Misconceptions and trade-offs

- A study with `STROBE` or `CONSORT` marked complete can still be biased; these guidelines target transparent reporting, not internal validity [@equator2026strobe].
- More variables in an AI-generated regression do not guarantee less confounding; timing and causal role of each variable matter [@hernan2016target].
- “The model ran” does not mean the estimand, coding, denominators, missingness, confidence intervals, or tables are correct. The worked 42/50 check catches only one class of error.
- A trial plan and a retrospective analysis differ in feasibility, costs, and bias structure. Choice requires clinical, ethics, and biostatistical review [@chan2025spirit; @hernan2016target].

```keytakeaways
- Start with the causal or diagnostic question and estimand.
- Choose design before choosing a reporting checklist.
- Define variables, time zero, outcomes, and missingness prospectively.
- Preserve the path from raw data to manuscript numbers.
- Test and independently review AI-drafted code and extraction.
- Keep literature notes separate from approved study records.
```

**Suggested visuals.** (1) Design/reporting matrix with rows randomized comparison, prospective cohort, retrospective cohort, diagnostic accuracy and columns core question, major bias, reporting guideline; sources: target-trial framework, EQUATOR, SPIRIT/CONSORT, STARD [@hernan2016target; @equator2026strobe; @chan2025spirit; @hopewell2025consort; @bossuyt2015stard]. (2) Provenance and analysis review flow showing approved data → dictionary → raw extract → checked derivations → frozen analysis → independent review → result table; source: proposed workflow informed by SPIRIT, CONSORT, and NIH DMS, no measured performance claim [@chan2025spirit; @hopewell2025consort; @nih2020dms]. (3) Synthetic missingness table from the 50/50, 42/40 counts above; clearly label all values invented.

## Open questions / UNVERIFIED claims

- No primary evaluation located here that validates Gemini Notebook for orthopedic evidence extraction or research-gap identification. Do not transfer Konet or Mahmoudi accuracy values to it.
- No evidence located that Obsidian, on its own, meets an institution's clinical data-capture, statistical-analysis, or medical-record requirements. The official backlinks page supports only note linking; requirements depend on local policy and deployment.
- No primary evaluation located here that an AI-written orthopedic protocol, dictionary, quality-check suite, or analysis script improves accuracy or saves time versus expert-written work. Present these as proposed, supervised workflows.
- The online Cochrane Chapter 10 currently states an update in **November 2026**, later than this report's **2026-11-08** date. It is excluded as contemporaneous evidence for heterogeneity claims; retain general discussion via other verified sources or recheck when the date issue resolves.
- The original document's specific intended procedure, rehabilitation contrast, study population, journal, data system, and local governance are not specified in this group. All applied values are synthetic.
