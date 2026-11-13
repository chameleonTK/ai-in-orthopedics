# Evidence-First Orthopedic Research with AI — Outline

Status: approved
Language: en | Audience: technical readers new to the field, especially orthopedic surgeons | Depth: comprehensive | Date: 2026-11-08

The user approved the six research topics in `../topics.md` and authorized research. Preserve these six section titles and their order. Target 25–35 body pages, 35–55 references, and 10–14 figures or tables, plus front matter and references. Use one synthetic running example: comparing two postoperative rehabilitation approaches after a common orthopedic procedure. Do not present that example as clinical advice or invented evidence.

## Research questions

1. Where can AI improve the speed and clarity of orthopedic research without taking over methodological or clinical decisions?
2. How can a surgeon move from a clinical problem to a feasible, answerable research question?
3. How should conventional database searches, citation networks, and AI summaries be combined and verified?
4. How can evidence matrices reveal plausible research gaps without mistaking missing retrieval for a genuine gap?
5. Which design, analysis, manuscript, and submission tasks require independent human review and disclosure?
6. What are the current, primary-source-supported capabilities and limitations of the named research tools and journal policies?

## Topics

### 1. From clinical problem to research question   [group A]
- Translate a specific clinical uncertainty into a PICO-style question; define population, intervention, comparator, outcomes, time frame, and important confounders.
- Assess clinical importance, feasibility, ethics, and novelty with the surgeon and biostatistician; use AI to propose alternatives, then reject unsupported ones.
- Examine STORM as a pre-writing and outline-generation example; distinguish its Wikipedia-style task from validated clinical question development.
- Key sources: *Developing an Idea into a Research Question*, https://pubmed.ncbi.nlm.nih.gov/36097337/ ; STORM original paper, https://aclanthology.org/2024.naacl-long.347/ ; STORM project repository, https://github.com/stanford-oval/storm
- Expected visual: question-formulation flow from clinical uncertainty to PICO, feasibility review, and final human decision.

### 2. Literature search and discovery   [group A]
- Build and record a reproducible search with synonyms, field tags, MeSH terms, databases, dates, and limits; distinguish discovery from a systematic review search.
- Compare PubMed and Scopus retrieval with Consensus summaries, ResearchRabbit citation and author networks, and Connected Papers similarity maps.
- Verify the original articles and citation metadata; capture search versions, dates, and inclusion rules so another researcher can repeat the search.
- Key sources: NLM *PubMed User Guide*, https://pubmed.ncbi.nlm.nih.gov/help/ ; *PRISMA 2020 Statement*, https://pmc.ncbi.nlm.nih.gov/articles/PMC8005924/ ; ResearchRabbit's methodology, https://learn.researchrabbit.ai/en/articles/13545485-how-researchrabbit-uses-ai-and-where-we-don-t ; Connected Papers' explanation, https://www.connectedpapers.com/about
- Expected visuals: search-log table; diagram distinguishing database retrieval, citation discovery, and AI-generated synthesis.

### 3. Evidence synthesis and research gaps   [group B]
- Create a literature matrix with design, population, intervention, comparator, outcomes, follow-up, results, limitations, and relevance.
- Compare concordant and conflicting results; examine heterogeneity, risk of bias, missing outcomes, underrepresented populations, and follow-up duration.
- Investigate Gemini Notebook as a source-bounded reading aid, including citations and source-selection limits; check every matrix cell against the original article.
- Treat a proposed gap as a hypothesis until systematic searching and domain review show it is not merely a search omission.
- Key sources: *PRISMA 2020 Statement*, https://pmc.ncbi.nlm.nih.gov/articles/PMC8005924/ ; Google *Add or discover new sources for your notebook*, https://support.google.com/gemininotebook/answer/16215270 ; Google *Create and add notes in Gemini Notebook*, https://support.google.com/gemininotebook/answer/16262519 ; Consensus' explanation of its search and synthesis, https://consensus.app/home/resources/how-consensus-works/
- Expected visuals: example evidence-matrix table using explicitly synthetic entries; gap-validation decision tree.

### 4. Study design, data collection, and analysis   [group B]
- Match the research question to observational, randomized, diagnostic, or other appropriate design with methodological consultation; separate reporting checklists from study-design advice.
- Specify variables, definitions, outcomes, missing-data handling, confounders, analysis plan, and provenance before AI-assisted extraction or code generation.
- Assess where AI might assist protocol drafting, data dictionaries, quality checks, code review, and literature-note organization, with independent testing and governance.
- Clarify Obsidian as a note-linking and knowledge-organization tool, not a validated data-capture, statistical-analysis, or clinical record system.
- Key sources: STROBE guidance, https://equator-network.org/reporting-guidelines/strobe/ ; SPIRIT and CONSORT current statements, https://www.consort-spirit.org/published-statements ; Obsidian official backlinks documentation, https://obsidian.md/help/plugins/backlinks ; ICMJE manuscript and AI-use recommendations, https://www.icmje.org/recommendations/browse/artificial-intelligence/
- Expected visuals: design-and-reporting-guideline matrix; data/provenance and analysis-review workflow.

### 5. Manuscript drafting and audit   [group C]
- Use AI for language and structure while preserving the author's ownership of analysis, interpretation, and claims.
- Audit results–discussion consistency, citation support, overstatement, figures, tables, and methodological omissions against the source data and reporting guideline.
- Evaluate Stanford Agentic Reviewer as an experimental feedback tool; note its stated English and arXiv grounding limitations before applying it to orthopedic papers.
- Explain documented fabricated-reference risk and a practical citation-verification sequence.
- Key sources: original fabricated-reference evaluation, https://pubmed.ncbi.nlm.nih.gov/37337480/ ; ICMJE AI-use guidance, https://www.icmje.org/recommendations/browse/artificial-intelligence/ai-use-by-authors.html ; Stanford Agentic Reviewer technical overview, https://paperreview.ai/tech-overview ; STROBE guidance, https://equator-network.org/reporting-guidelines/strobe/
- Expected visuals: manuscript-audit checklist; claim-to-evidence trace table; human/AI drafting workflow.

### 6. Submission and disclosure   [group C]
- Use journal-finding suggestions to shortlist venues, then independently check aims and scope, article types, indexing, charges, and current author instructions.
- Examine Elsevier Journal Finder as a discovery aid, not an endorsement of any specific journal or prediction of acceptance.
- Verify current ICMJE and individual-journal AI disclosure, authorship, confidentiality, and review policies; distinguish 2023 JBJS editorial guidance from any newer JBJS policy.
- Record the exact AI tools, versions, purposes, and human checks when a journal requires them.
- Key sources: Elsevier Journal Finder, https://journalfinder.elsevier.com/ ; current ICMJE recommendations, https://www.icmje.org/recommendations/browse/artificial-intelligence/ ; JBJS orthopaedic publishing editorial, https://www.jbjs.org/reader.php?name=JBJS.23.00293.pdf&rsuite_id=6d289e5f-0af9-4d69-84f4-f6b6081c9064&type=pdf ; JBJS policy landing page, https://www.jbjs.org/policies.php
- Expected visuals: journal-selection criteria table; AI-use disclosure decision table.

## Research groups

- **A:** topics 1–2, question formation and discovery.
- **B:** topics 3–4, evidence synthesis and research methods.
- **C:** topics 5–6, manuscript review and submission.

## Source-thin and time-sensitive areas

1. The source plan's proposed Obsidian role in data collection is not established; research should assess it as note organization only unless a stronger primary source supports more.
2. Stanford Agentic Reviewer has project documentation, but its evaluation is in AI conference reviews rather than orthopedic manuscripts; do not generalize its performance.
3. The JBJS policy landing page is not readable in the current web extraction. Use the publisher's 2023 editorial and accessible current author policy where available; flag any unverified current rule.

## Out of scope

- Conducting an actual systematic review, meta-analysis, patient-data analysis, or clinical study.
- Uploading confidential manuscripts or patient information into any third-party tool.
- Treating AI-generated summaries, citations, scores, or journal matches as evidence without original-source verification.
- Giving a definitive journal-policy interpretation from an inaccessible or superseded page.
