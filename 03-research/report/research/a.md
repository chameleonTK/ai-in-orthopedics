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

## Open questions / UNVERIFIED claims

1. Connected Papers' current graph construction, coverage, and features: official About page was not directly readable because it delivered only a JavaScript shell [@connectedpapers2026about]. The eventual report should either find accessible official documentation or mention it only as a tool to investigate.
2. No evidence found that STORM improves orthopedic research-question validity, protocol feasibility, novelty, or patient outcomes. Do not extrapolate from Wikipedia-style article ratings [@shao2024storm].
3. The illustrative PubMed strategy was not executed or peer-reviewed, and no hit count or recall estimate is available. Do not imply it is a validated search [@nlm2026pubmedhelp] [@mcgowan2016press].
4. Vendor product features and Scopus/PubMed indexing behavior may change after 2026-11-08; validate again for publication [@consensus2026how] [@researchrabbit2026methods] [@elsevier2026scopusadvanced] [@nlm2026pubmedhelp].
