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

- **JBJS current full AI policy**: `https://www.jbjs.org/policies.php` yielded only a tag-manager iframe on 2026-11-08. The full current terms, especially whether Methods plus Acknowledgments is still required and any version/prompt/image specifics for *JBJS* research articles, are unverified. The 2023 editorial and OrthoBuzz form have different dates and scopes.
- **Journal Finder live app**: `https://journalfinder.elsevier.com/` produced no readable lines. Official Elsevier guidance verifies title/abstract matching to Elsevier journals, but not the app's ranking formula, current candidate set, fees, scores or acceptance probabilities.
- No specific target journal or manuscript was supplied for this group, so actual scope fit, article category, APC, indexing status, submission checklist and current per-journal AI policy have not been checked.
- Stanford Agentic Reviewer has no orthopedic manuscript validation in the sources examined. Its ICLR 2025 correlations/AUC must not be generalized to clinical quality or predicted acceptance.
