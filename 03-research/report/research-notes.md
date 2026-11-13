# Evidence-First Orthopedic Research with AI — Research Notes

Original web sources accessed **2026-11-08**; practical-route source pages rechecked **2026-11-09**. Time-sensitive facts carry **(verified Nov 2026)**. Citations are `[@bibkey]`.

## Practical tool route added for the report

The report's early platform table maps each tool to one artifact in a synthetic TKA rehabilitation project: STORM generates candidate viewpoints and questions; PubMed and Scopus hold exact dated searches; Consensus and ResearchRabbit suggest supplementary candidates; Connected Papers is an optional landscape view with its graph method unverified; Gemini Notebook drafts a source-linked matrix from selected full texts; Obsidian links reading notes; Stanford Agentic Reviewer proposes manuscript critique; and Elsevier Journal Finder proposes a journal shortlist. The investigator verifies original papers, study-level matrix cells, manuscript claims, and live journal instructions. The end-to-end sequence was **not executed or evaluated** and claims no retrieval count, treatment effect, or clinical benefit. Each platform role is supported or bounded by the original and official sources already cited in the notes [@shao2024storm] [@nlm2026pubmedhelp] [@elsevier2026scopusadvanced] [@consensus2026how] [@researchrabbit2026methods] [@connectedpapers2026about] [@google2026notebooksources] [@obsidian2026backlinks] [@jiang2026reviewer] [@elsevier2026selection].

<!-- Scope paragraph: audience, depth, what is in/out. -->

# Group A research notes: question formation and literature discovery

Scope: approved Level 3 topics 1–2 for orthopedic surgeons who are technical readers new to AI research tools. Sources accessed 2026-11-08. Named product capabilities are time-sensitive as of that access date. All clinical examples below are synthetic teaching examples, not patient data or evidence of a treatment effect.

## From clinical problem to research question

### Definitions and mechanism

A *clinical problem* is an observed uncertainty that matters to a decision, such as whether two rehabilitation pathways differ in a patient-important outcome. A *research question* states the population, intervention or exposure, comparator, and outcome in a way that can determine eligible studies and a feasible design. Stark and Woods give the orthopedic surgeon a PICO formulation; their short Clinical Spine Surgery article is guidance, not an empirical validation of PICO [@stark2023question]. AHRQ's comparative-effectiveness methods guide expands this to PICOTS: population, intervention, comparator, outcomes, timing, and setting, including the policy/practice context (Chapter 2, Table 6) [@ahrq2014methods]. Covvey and colleagues distinguish PICO's clarity from the FINER test of whether the question is feasible, interesting, novel, ethical, and relevant; this is a methodological commentary, not a measured effect of the mnemonic [@covvey2024question].

The practical sequence is: (1) write the surgeon's actual clinical uncertainty in one sentence; (2) specify the decision and candidate outcomes before asking an AI tool; (3) fill in P, I, C, O, and, where helpful, T and S; (4) ask AI to expose missing alternatives, synonyms, confounders, and ambiguous outcome definitions; (5) review feasibility, ethics, importance, and novelty with clinicians, patients where relevant, information specialists, and a biostatistician; (6) search prior work and revise the question; (7) freeze the final question and protocol before data collection. The AHRQ guide says key questions guide search, inclusion criteria, extraction, synthesis, and reporting, so imprecision at the first step propagates downstream [@ahrq2014methods]. These steps are a proposed workflow synthesized from the sources; no source validates this exact seven-step sequence as a package.

### Worked orthopedic example

**Illustrative only:** “Among adults after elective total knee arthroplasty at one center (P/S), does a structured home rehabilitation programme (I), compared with supervised outpatient rehabilitation (C), change a prespecified patient-reported function score at 12 weeks (O/T)?” The clinician must specify the exact programme, comparator intensity, PROM instrument, meaningful difference, exclusions, co-interventions, follow-up schedule, and who will measure outcomes. AHRQ's PICOTS guidance makes explicit why “usual care” must be defined, patient-valued outcomes chosen, and follow-up and setting stated [@ahrq2014methods]. Potential confounding by baseline function, comorbidities, or access to rehabilitation must be addressed in design and analysis; these variables are *candidate* confounders for this hypothetical study, not claims about an observed cohort [@ahrq2014methods]. AI can list candidate terms and omissions but has no access to the clinic's actual case mix, resources, or ethics review decision unless supplied by authorized staff.

### AI's appropriate role and the STORM example

STORM (Synthesis of Topic Outlines through Retrieval and Multi-perspective Question Asking) is an original research system for drafting Wikipedia-like articles, not a validated clinical research-question generator. Its pipeline finds related article structures, generates perspectives, simulates follow-up questions grounded in retrieved web sources, and refines an outline (paper §3.1–3.3) [@shao2024storm]. The official project repository confirms that the authors release code and describes the knowledge-curation workflow; current repository contents are time-sensitive as accessed 2026-11-08 [@stanford2026stormrepo]. In the paper's human evaluation, 10 experienced Wikipedia editors rated 20 pairs of STORM and outline-driven RAG (oRAG) articles; each pair had two editors. Table 6 reports the share rated at least 4/7 for organization as 70.0% versus 45.0% and coverage as 67.5% versus 57.5%. The paired-test p values were 0.005 for organization and 0.084 for coverage. The latter should not be described as a statistically established coverage gain at a conventional 0.05 threshold. The same table reports equal verifiability-good rates of 67.5% and p=0.843 [@shao2024storm]. These are article-quality ratings on a Wikipedia-derived dataset, not orthopedic protocol quality, novelty, feasibility, or clinical value. The paper itself identifies source-bias transfer, false connections between facts, and verifiability limits (§8) [@shao2024storm].

One useful *adaptation* is to have AI pose distinct perspectives (surgeon, patient, physiotherapist, statistician) to reveal missing questions, then require those humans to approve the final question. This is an inference from STORM's perspective-guided mechanism, not a tested clinical method [@shao2024storm].

### Trade-offs and misconceptions

- Narrow questions improve answerability and search precision, but excessive narrowing can exclude relevant populations and make recruitment infeasible. AHRQ treats key-question development as iterative and stakeholder-facing [@ahrq2014methods].
- A seemingly new question is not necessarily novel: missing papers may reflect vocabulary, database coverage, indexing lag, or incomplete citation chasing [@nlm2026pubmedhelp] [@hirt2024tarcis]. Novelty requires a documented search and domain review.
- PICO/PICOTS is a formulation aid, not proof that a particular study design is ethical or powered, and not a substitute for statistical consultation [@stark2023question] [@ahrq2014methods].
- STORM's success on Wikipedia-like articles does not demonstrate that it can produce defensible orthopedic hypotheses or protocols. Its evaluation does not contain clinical outcomes [@shao2024storm].

### Evidence and source quality

The strongest directly relevant source for the orthopedic framing is Stark and Woods' surgeon-facing PICO article; it provides a clear mechanism but no measured comparative effectiveness [@stark2023question]. The AHRQ methods guide is an original agency methods document and includes the specific PICOTS components in Chapter 2, Table 6 [@ahrq2014methods]. The STORM experiment measures outline/article organization and coverage in a different domain, and its own Table 6 limits the interpretation of coverage and verifiability [@shao2024storm]. This difference in study object explains why STORM can inspire a question-generation exercise without justifying a claim of improved clinical research quality.

```keytakeaways
- Start from a decision-relevant clinical uncertainty.
- Specify population, comparison, outcome, timing, and setting.
- Use AI to expose omissions, then let experts decide.
- Check feasibility and novelty with data and a documented search.
- STORM evidence concerns Wikipedia-style writing, not clinical protocols.
```

Suggested visuals:
1. **Question-formation flow:** clinical uncertainty → PICOTS → candidate AI questions → feasibility/ethics/novelty checks → clinician-approved question. Cite Stark, AHRQ, and Covvey; label as a synthesis, not a validated sequence [@stark2023question] [@ahrq2014methods] [@covvey2024question].
2. **Synthetic PICOTS table:** show each component of the total-knee example; no real patients or outcomes. Cite AHRQ for the component definitions [@ahrq2014methods].
3. **STORM evidence boundary:** article-writing evaluation on one side and untested clinical-question use on the other. If using numbers, reproduce Table 6's exact denominators, rating threshold, and p values [@shao2024storm].

## Literature search and discovery

### Definitions and mechanism

A *reproducible database search* records where, when, and how records were retrieved, including the database and platform, complete query strings, dates, limits, and supplementary methods. A *discovery tool* suggests adjacent papers or summarizes retrieved results; it can expand the candidate set but does not itself establish comprehensive retrieval. PRISMA 2020 item 7 requires complete strategies for all databases, registers, and websites searched in a systematic review, while item 8 asks authors to report the study-selection process and any automation used [@page2021prisma]. PRISMA-S was developed through a three-stage Delphi and consensus process and contains 16 reporting items (abstract and checklist); its authors explicitly say it is reporting guidance, not a tool for conducting or rating the quality of a search [@rethlefsen2021prismas].

A defensible search proceeds in this order: identify concepts from the question; collect spelling and terminology variants; map controlled vocabulary such as MeSH; construct Boolean sets with OR within concepts and AND between concepts; add justified limits; run the query in each platform, translating syntax rather than copying blindly; save exact strings and dates; export records and deduplicate; screen against prespecified criteria; then use references, forward citations, and discovery tools as documented supplementary routes. NLM's PubMed Help describes Advanced Search, field tags, Search Details/automatic term mapping, and MeSH; it also notes that quoted phrases and field tags can alter mapping, so the displayed translation should be inspected [@nlm2026pubmedhelp]. Elsevier's current Scopus support document, accessed 2026-11-08, documents `TITLE-ABS-KEY`, Boolean and proximity operators, and warns that searching specific fields can exclude documents lacking those fields [@elsevier2026scopusadvanced]. Scopus's indexed content and coverage are governed by its selection policy; it is a database with its own coverage, not an interchangeable copy of PubMed [@elsevier2026scopuscontent].

The PRESS 2015 guideline was built from a systematic review, expert survey, and consensus forum. Its six retained search-review elements are translation of question to concepts, Boolean/proximity operators, subject headings, text words, spelling/syntax/line numbers, and limits/filters (PubMed abstract). The survey favored peer review of a MEDLINE strategy before translation to other databases [@mcgowan2016press]. For a formal review, an information specialist can use PRESS to catch errors before final execution; applying PRESS does not alone prove retrieval completeness.

### Complementary discovery tools, checked 2026-11-08

- **ResearchRabbit:** Its official documentation says its core recommendations use citation, reference, shared-citation, and author relations, not an LLM. It can start from seed papers and explore related work; this makes it useful for finding terminology and author networks that a keyword search may miss. The vendor does not establish that its graph alone yields complete recall for a systematic review [@researchrabbit2026methods] [@researchrabbit2025finding].
- **Consensus:** The official help states that it retrieves papers before producing AI summaries and attaches citations; the vendor acknowledges that a model can misinterpret a paper. It is useful for quick orientation and candidate-paper discovery, but every substantive result still needs the original paper checked. Product features and corpus descriptions may change; access date 2026-11-08 [@consensus2026how].
- **Connected Papers:** Listed in the source plan as a literature-landscape tool. Its official `/about` page returned only a JavaScript shell to the source reader. Its precise graph algorithm and current capabilities could not be verified from a directly readable official page in this pass; do not describe co-citation/bibliographic-coupling mechanics as confirmed here. A later researcher may verify it with an accessible official document, otherwise label it UNVERIFIED [@connectedpapers2026about].
- **Scopus and PubMed:** Both support structured retrieval, but their coverage, indexing, field syntax, and platform behavior differ. Record the complete platform-specific strategy and search date rather than only a shared keyword list [@nlm2026pubmedhelp] [@elsevier2026scopusadvanced] [@elsevier2026scopuscontent].

### Worked search example

For the **synthetic** total-knee rehabilitation question from topic 1, start with concept blocks rather than pasting the whole question into a chatbot. An *illustrative, not executed or validated* PubMed logic sketch is `(total knee arthroplasty OR knee replacement) AND (home rehabilitation OR home exercise) AND (outpatient physiotherapy OR supervised rehabilitation)`. The actual strategy must add relevant MeSH headings, variants, field tags, limits, and database-specific syntax after testing against known relevant papers; it must be reviewed for missed terms and over-restriction [@nlm2026pubmedhelp] [@mcgowan2016press]. Do not present this sketch as a final systematic-review query or report a fabricated hit count.

A minimal search log is: database; platform; exact query; run date and time zone; years covered; filters; records retrieved; export file/version; deduplication method; seed records and dates for any forward/backward citation search. PRISMA-S explicitly asks for detailed documentation of information sources and methods, including web searches, databases, dates, and updates [@rethlefsen2021prismas]. The TARCiS statement's author-accepted manuscript reports a four-round Delphi with 27 methodological experts and 10 recommendations. The authors' University of Basel summary specifically recommends recording seed references, direction (backward/forward/co-cited/co-citing), dates, iterations, citation indexes, deduplication, screening, and counts; it says standalone citation searching should not be used where completeness of recall is the aim [@hirt2024tarcis] [@basel2026tarcis].

### Evidence, limitations, and disagreements

The Cochrane Handbook describes sensitive term-based searching as the core of intervention reviews and also addresses supplementary searches because databases can miss relevant studies. Its current Chapter 4 warns that search performance needs investigation and explains controlled vocabulary and field-tag syntax for MEDLINE/PubMed. This is methodological guidance, not evidence that one named discovery product achieves a particular recall [@cochrane2024searching]. TARCiS supports backward and forward citation searching as supplementary methods for difficult-to-search topics, but explicitly advises against standalone citation searching where completeness matters [@hirt2024tarcis]. PRISMA-S adds how to report the search; PRESS addresses peer review of the strategy. They are complementary, not competing standards [@rethlefsen2021prismas] [@mcgowan2016press].

There is a meaningful disagreement between what a vendor's interface suggests (“relevant papers,” AI synthesis) and what a formal evidence synthesis needs (auditable coverage and selection). This is a difference of task, not necessarily a contradiction about the product. ResearchRabbit's own documentation positions it as discovery based on relations [@researchrabbit2026methods]; Consensus says it can misread papers despite citation grounding [@consensus2026how]. Neither official source demonstrates that the tool can replace a documented, multi-source systematic search. PRISMA-S itself notes that some supplementary methods are inherently difficult to reproduce, which strengthens the case for logging seeds and dates [@rethlefsen2021prismas].

Common misconceptions:
- A single search box or AI answer is not a complete review. Retrieval, screening, extraction, appraisal, and synthesis are separate processes [@page2021prisma] [@cochrane2024searching].
- Citation counts and visually central nodes indicate influence or similarity, not study validity or effect size; the original methods and results must be read [@researchrabbit2025finding].
- Scopus `TITLE-ABS-KEY` syntax does not transfer verbatim to PubMed MeSH syntax [@elsevier2026scopusadvanced] [@nlm2026pubmedhelp].
- A paper being cited by an AI summary does not ensure the summary interpreted it correctly; the vendor itself acknowledges this [@consensus2026how].

```keytakeaways
- Save exact searches, platforms, dates, and limits.
- Review search logic before translating it across databases.
- Use citation graphs to supplement documented retrieval.
- Check AI summaries against original papers.
- Report seeds, iterations, and screening for citation searches.
```

Suggested visuals:
1. **Three-lane retrieval diagram:** structured databases → records; citation networks → supplementary candidates; AI summaries → orientation. All routes converge on original-paper screening. Cite NLM, Scopus, TARCiS, ResearchRabbit, and Consensus [@nlm2026pubmedhelp] [@elsevier2026scopuscontent] [@hirt2024tarcis] [@researchrabbit2026methods] [@consensus2026how].
2. **Search-log table:** columns listed above, using synthetic/example entries only; cite PRISMA-S and TARCiS [@rethlefsen2021prismas] [@hirt2024tarcis].
3. **Syntax translation table:** PubMed MeSH/`[tiab]` versus Scopus `TITLE-ABS-KEY`; source current official help, with no fabricated result counts [@nlm2026pubmedhelp] [@elsevier2026scopusadvanced].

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

# Level 3 research notes — Group C

Sources accessed 2026-11-08. The postoperative rehabilitation example throughout is **synthetic**, not a report of an actual study, clinical advice, or a proposed journal submission. Current product and policy details are dated to access.

## Manuscript drafting and audit

### Definition and purpose

A manuscript audit is a trace from each substantive claim to the protocol, data, analysis, figure or cited original source that supports it. Drafting can improve readability and structure, but the author retains responsibility for methods, results, interpretation, originality and citations. The ICMJE says humans are accountable for all submitted material, must review and edit AI output, and must not list or cite an AI tool as an author or primary evidentiary source [@icmje2026authors]. Its manuscript recommendations (§§3b–3f) require methods sufficient for reproduction, effect estimates with uncertainty, absolute denominators, consistency of abstract with body, and discussion aligned with the totality of evidence and limitations [@icmje2026manuscript].

### Audit mechanism, step by step

1. **Freeze a claim ledger.** Give each major abstract/discussion claim an ID; note the corresponding outcome, time point, analysis population, table/figure cell, and original source or dataset. If no trace exists, remove or rewrite the claim. Keep exploratory and prespecified analyses distinct (ICMJE §§3d–3f) [@icmje2026manuscript].
2. **Reconcile numbers.** Compare trial flow and missing data across text, tables, figures, supplements and abstract. Check denominators before percentages; rerun descriptive tables and main model from frozen code. ICMJE §3e requests absolute numbers behind derived percentages and appropriate uncertainty, not only P values [@icmje2026manuscript].
3. **Audit reporting.** Select the current checklist for the actual design: CONSORT 2025 for randomized trials, STROBE for observational studies, STARD for diagnostic accuracy, PRISMA 2020 for systematic reviews. These are reporting guides, not proof of valid design or absence of bias [@hopewell2025consort; @vonelm2007strobe; @bossuyt2015stard; @page2021prisma; @equator2026strobe].
4. **Check interpretation.** Does the title or conclusion imply causality from a nonrandomized comparison? Are the primary result, uncertainty, harms, follow-up and important limitations in the abstract and discussion? Are subgroup findings presented as exploratory when not prespecified? Human clinical and statistical reviewers decide whether an effect is meaningful and whether a caveat changes the message [@icmje2026manuscript; @hernan2016target].
5. **Verify every reference twice:** (a) bibliographic identity (authors, title, venue, year, DOI/PMID, correction status); (b) support (the cited page/table actually backs the particular claim, population and magnitude). The first alone cannot detect citation misrepresentation. Do not accept references supplied only by a model [@icmje2026authors; @bhattacharyya2023references; @walters2023citations].
6. **Document AI assistance.** Record tool name/version, date, purpose, inputs that could be disclosed, outputs retained, human edits/checks, and the placement required by the target journal. ICMJE currently says authors should describe AI use in both cover letter and submitted work; AI used to conduct the study should be described in Methods in enough detail to replicate, including tool/version/prompts when applicable [@icmje2026authors; @icmje2026manuscript]. Institution-approved handling is required for protected or unpublished materials; reviewer/editor manuscript confidentiality has a distinct rule [@icmje2026reviewers].

### Worked synthetic audit

Imagine a draft abstract saying, “Supervised rehabilitation significantly improves 12-month function for all patients.” The **invented** results table gives adjusted mean difference +4 points, 95% CI −2 to +10, for 82 of 100 randomized participants with observed 12-month scores. The audit flags four issues: (i) the interval crosses zero, so the stated certainty is unsupported; (ii) 18/100 outcomes are missing and must be reported/handled; (iii) “for all patients” overgeneralizes beyond the observed and eligible groups; (iv) the clinical meaning of 4 score points is unspecified. A defensible illustrative sentence is: “In this hypothetical dataset, the 12-month estimate was imprecise (+4 points; 95% CI −2 to +10) among 82 participants with observed outcomes; missing data and clinical importance require assessment.” No clinical inference is intended. The audit pattern follows ICMJE requirements on effect size, uncertainty, denominators and limitations [@icmje2026manuscript].

### What the original evaluations measured

Bhattacharyya et al. prompted **ChatGPT-3.5** to write 30 short medical papers, yielding **115** references. Their abstract's Methods and Results report **47% fabricated**, **46% real but inaccurate**, and **7% real and accurate** after checking Medline, Google Scholar and DOAJ. This is a deliberately generated 2023 test set, not a present-day rate for every model or orthopedic manuscript [@bhattacharyya2023references]. Walters and Wilder evaluated **636** citations from **84** generated reviews on **42 multidisciplinary topics**: their abstract reports fabricated citations in **55%** of GPT-3.5 and **18%** of GPT-4 citations; substantive errors affected **43%** and **24%**, respectively, of the remaining real citations. The tasks, prompts and definitions differ, but both studies justify item-level verification, not a universal percentage [@walters2023citations].

For reviewer-style feedback, Liang et al.'s original study compared GPT-4 comments with human reviews of research papers and surveyed **308 researchers** in AI and computational biology. Their abstract reports average overlap of 30.85% (Nature portfolio) and 39.23% (ICLR) for model–human feedback, versus 28.58% and 35.25% between human reviewers; **57.4%** of surveyed users rated model feedback helpful or very helpful. These are feedback overlap and user-perception measures, not proof that a tool detects all scientific errors or improves orthopedic acceptance [@liang2024feedback].

### Stanford Agentic Reviewer: narrow evaluation and use

As of **2026-11-08**, the project technical overview says the tool converts a submitted PDF to Markdown, searches arXiv for related work, summarizes selected papers and produces a review. It supports English-language papers, and the authors themselves expect better grounding in fields where recent work appears on arXiv than in other fields [@jiang2026reviewer]. For a score experiment, the developers sampled **300 ICLR 2025 submissions**, excluded **3** withdrawn papers, trained a seven-dimension-to-score linear regression on **150** papers and tested on **147**. Reported Spearman correlation was **0.41** between two human scores versus **0.42** between AI and one human score; acceptance AUC was **0.84** for one human score and **0.75** for the AI score. The overview's “Towards human-level reviews” section itself says this AUC comparison is imperfect because the human score partly informed the actual acceptance decision [@jiang2026reviewer]. This is an AI-conference, arXiv-grounded evaluation. It does not establish scientific validity, acceptance prediction or peer-review equivalence for orthopedic manuscripts. Use generated comments as prompts for author checks, then seek domain and statistical review. No confidential manuscript should be uploaded without appropriate rights and governance; journal reviewers have specific confidentiality obligations [@icmje2026reviewers].

### Misconceptions, trade-offs, and applied angle

- Fluent prose cannot repair a flawed endpoint, missing outcomes or unsupported causal interpretation [@icmje2026manuscript].
- A valid DOI is not enough; the source must support the exact claim and may have corrections [@icmje2026authors].
- A high AI-review score is not a journal decision, especially across domains [@jiang2026reviewer].
- AI-assisted language editing may help clarity, but the extra audit, disclosure and confidentiality work must be budgeted. No orthopedic productivity gain is established here [@icmje2026authors; @jiang2026reviewer].

```keytakeaways
- Trace each important claim to a result or original source.
- Reconcile abstract, text, tables, figures and denominators.
- Audit causal language and uncertainty with clinical and statistical reviewers.
- Verify citation identity and claim support separately.
- Treat AI review comments as prompts for checking, not verdicts.
- Record and disclose AI assistance under the target policy.
```

**Suggested visuals.** (1) Claim-to-evidence trace table: synthetic draft sentence → result cell → source/data check → corrected sentence, using the +4 (−2,+10) example; design grounded in ICMJE sections 3b–3f [@icmje2026manuscript]. (2) Manuscript audit workflow: frozen protocol/analysis → reproducible results → abstract/figures/discussion → reference verification → human sign-off, with design-specific checklist; sources: ICMJE and reporting statements [@icmje2026manuscript; @hopewell2025consort; @vonelm2007strobe]. (3) Reviewer-tool scope table: Stanford system's input, arXiv grounding, ICLR training/test, measured correlations/AUC and orthopedic generalization gap [@jiang2026reviewer].

## Submission and disclosure

### Journal matching as candidate generation

Journal selection asks whether the work fits a journal's subject, audience, design/article type, scope, ethical and reporting requirements, visibility/indexing, publication model, cost, and practical timeline. A finder output is a shortlist; the authors still inspect the target's own current author guide. As of **2026-11-08**, Elsevier's official journal-selection page says Journal Finder matches a manuscript **title and abstract** to Elsevier journals and advises checking aims/scope, author instructions and recent papers [@elsevier2026selection]. The Journal Finder web app itself returned no readable content to the source reader, so its ranking algorithm, numerical match score, live coverage and acceptance prediction are **UNVERIFIED**; do not assert them [@elsevier2026finder]. Elsevier's journal AI policy confirms that it treats Journal Finder as assistance in identifying suitable journals, not a decision by an editor [@elsevier2026aipolicy].

### Submission checks: repeatable steps

1. Create a shortlist from analogous published papers and, if useful, Journal Finder. For each candidate, record URL and access date for the journal's aims/scope, article types, sample articles, word/figure limits, required checklist, data and ethics rules, fee model, indexing, AI policy, and contact page [@elsevier2026selection; @icmje2026manuscript].
2. Verify indexing in the authoritative database named in the claim. For MEDLINE, search the **NLM Catalog record** by ISSN and read “Current Indexing Status.” NLM explicitly says a catalog record or a single PubMed article does not prove the journal is currently indexed in MEDLINE [@nlm2026medlinefaq]. Do not conflate PubMed, PMC and MEDLINE.
3. Check current fees on the journal page, including subscription versus open-access options and any waivers, rather than copying a finder or search snippet. Elsevier's general guidance says article publishing charges vary by journal and points to journal homepages [@elsevier2026selection]. Exact fees for any target are not investigated here.
4. Read the target journal's author instructions immediately before submission, including manuscript structure, reporting checklist, data availability, permissions, and AI use. ICMJE is cross-journal guidance; a journal may impose a more specific disclosure form or placement [@icmje2026authors; @elsevier2026aipolicy].
5. Prepare the cover letter and submission metadata consistently with the manuscript: study design, novelty without exaggeration, funding/conflicts, trial registration if applicable, AI disclosure, and confirmation that all authors approved the version. ICMJE says AI use should be described in the cover letter and submitted work; it excludes AI tools from authorship [@icmje2026authors; @icmje2026authorship].
6. Preserve a timestamped policy snapshot or citation and disclosure log, because web policies can change. Do not infer acceptance likelihood from a scope match or estimated journal metric [@elsevier2026selection].

### Current AI policies and their differences

**ICMJE, accessed 2026-11-08.** The current author page says the journal should require disclosure at submission, and authors should describe use in **both cover letter and submitted work**; humans remain responsible for accuracy, integrity and originality; AI tools cannot be authors; generated material must be reviewed, and primary references must be original sources [@icmje2026authors]. Its manuscript guidance says AI used in the study's conduct belongs in reproducible Methods details, including tool, version and prompts where applicable [@icmje2026manuscript]. Reviewer rules are separate: reviewers must follow the journal's AI policy or seek permission, maintain manuscript confidentiality and disclose AI use to the journal [@icmje2026reviewers].

**Elsevier journals, policy updated June 2026 and accessed 2026-11-08.** The official policy says research-method AI (for example analysis/code) should be described in Methods; AI used in manuscript preparation requires a distinct declaration before references with tool name, purpose, author review and responsibility; basic spelling/grammar checkers and basic reference-manager use do not require that declaration. It permits AI tools for reference organization/suggestions with independent checks and disclosure when generative AI selects, collates, generates or edits references [@elsevier2026aipolicy]. Its figure policy differentiates explanatory illustrations and reproducible data visualizations from primary research images and requires specific disclosures [@elsevier2026aipolicy]. These are publisher-wide rules; the chosen journal's current instructions still matter.

**JBJS and related orthopaedic journals.** The **2023** editorial by the editors-in-chief of *JBJS*, *Clinical Orthopaedics and Related Research*, *The Bone & Joint Journal*, and *Journal of Orthopaedic Research* states that AI applications cannot be authors and that whether/how AI was used in research or reporting should be detailed in **Methods** and mentioned in **Acknowledgments** [@leopold2023orthopaedic]. The same editorial says policies would be adjusted as science develops. The current JBJS policy landing page was not readable by this source reader on **2026-11-08**, so the 2023 wording must not be presented as the verified current JBJS rule [@jbjs2026policy]. A current **OrthoBuzz submission form** hosted under JBJS requests disclosure of tool/version/use/prompts for that blog's submissions and links to the full JBJS AI policy. It is evidence about the OrthoBuzz form, **not** proof that the same details are required for every JBJS research article [@orthobuzz2026submit].

### Worked synthetic decision table

For the hypothetical rehabilitation paper, suppose the team used an LLM to revise the abstract's language, generate an analysis-code draft, and suggest five journals. A defensible record has three rows: (1) manuscript language: tool/version/date, exact sections, human edits and manuscript/cover-letter disclosure under ICMJE; (2) analysis code: tool/version/prompts, independent tests and reproducible Methods description; (3) journal suggestions: candidate list with each journal's primary author guide and scope check, not a claim of endorsement or acceptance. If an Elsevier journal is selected, add its separate pre-reference declaration. If JBJS is selected, read the live author guide/policy directly before filing; the current full policy text remains unverified in this research session [@icmje2026authors; @icmje2026manuscript; @elsevier2026aipolicy; @leopold2023orthopaedic].

### Misconceptions and trade-offs

- “Found in PubMed” does not equal “currently MEDLINE indexed” [@nlm2026medlinefaq].
- “Journal Finder recommended it” does not mean the article is in scope, affordable, or likely to be accepted [@elsevier2026selection].
- “ICMJE compliant” does not settle a journal's separate placement, image or submission-system questions [@icmje2026authors; @elsevier2026aipolicy].
- The 2023 JBJS editorial is evidence of a published position at that time; its policy-change warning makes current-policy verification necessary [@leopold2023orthopaedic].

```keytakeaways
- Generate a journal shortlist, then verify each primary author guide.
- Check indexing in the named index, by the journal's record.
- Confirm current fees, article type and reporting requirements.
- Disclose AI by purpose and follow the target journal's placement rules.
- Keep the 2023 JBJS editorial separate from unverified current policy.
```

**Suggested visuals.** (1) Journal-selection criteria matrix with blank cells for real candidates: scope, article type, audience, indexing record, fees, checklist, AI policy, access date; source: Elsevier selection guidance and NLM indexing FAQ [@elsevier2026selection; @nlm2026medlinefaq]. (2) AI-use disclosure decision table: language drafting, study methods/code, figure, reviewer work, journal matching → ICMJE/Elsevier requirements and target-journal check; source: current ICMJE and Elsevier policy [@icmje2026authors; @icmje2026reviewers; @elsevier2026aipolicy]. (3) Publication-policy timeline with a dated 2023 JBJS editorial, current 2026 ICMJE and Elsevier pages, and an “unreadable/current rule unverified” marker for JBJS policy [@leopold2023orthopaedic; @icmje2026authors; @elsevier2026aipolicy; @jbjs2026policy].

## Open questions / UNVERIFIED claims

### Group a
1. Connected Papers' current graph construction, coverage, and features: official About page was not directly readable because it delivered only a JavaScript shell [@connectedpapers2026about]. The eventual report should either find accessible official documentation or mention it only as a tool to investigate.
2. No evidence found that STORM improves orthopedic research-question validity, protocol feasibility, novelty, or patient outcomes. Do not extrapolate from Wikipedia-style article ratings [@shao2024storm].
3. The illustrative PubMed strategy was not executed or peer-reviewed, and no hit count or recall estimate is available. Do not imply it is a validated search [@nlm2026pubmedhelp] [@mcgowan2016press].
4. Vendor product features and Scopus/PubMed indexing behavior may change after 2026-11-08; validate again for publication [@consensus2026how] [@researchrabbit2026methods] [@elsevier2026scopusadvanced] [@nlm2026pubmedhelp].

### Group b
- No primary evaluation located here that validates Gemini Notebook for orthopedic evidence extraction or research-gap identification. Do not transfer Konet or Mahmoudi accuracy values to it.
- No evidence located that Obsidian, on its own, meets an institution's clinical data-capture, statistical-analysis, or medical-record requirements. The official backlinks page supports only note linking; requirements depend on local policy and deployment.
- No primary evaluation located here that an AI-written orthopedic protocol, dictionary, quality-check suite, or analysis script improves accuracy or saves time versus expert-written work. Present these as proposed, supervised workflows.
- The online Cochrane Chapter 10 currently states an update in **November 2026**, later than this report's **2026-11-08** date. It is excluded as contemporaneous evidence for heterogeneity claims; retain general discussion via other verified sources or recheck when the date issue resolves.
- The original document's specific intended procedure, rehabilitation contrast, study population, journal, data system, and local governance are not specified in this group. All applied values are synthetic.

### Group c
- **JBJS current full AI policy**: `https://www.jbjs.org/policies.php` yielded only a tag-manager iframe on 2026-11-08. The full current terms, especially whether Methods plus Acknowledgments is still required and any version/prompt/image specifics for *JBJS* research articles, are unverified. The 2023 editorial and OrthoBuzz form have different dates and scopes.
- **Journal Finder live app**: `https://journalfinder.elsevier.com/` produced no readable lines. Official Elsevier guidance verifies title/abstract matching to Elsevier journals, but not the app's ranking formula, current candidate set, fees, scores or acceptance probabilities.
- No specific target journal or manuscript was supplied for this group, so actual scope fit, article category, APC, indexing status, submission checklist and current per-journal AI policy have not been checked.
- Stanford Agentic Reviewer has no orthopedic manuscript validation in the sources examined. Its ICLR 2025 correlations/AUC must not be generalized to clinical quality or predicted acceptance.
