# Independent validation — Level 3 RESEARCH

Date: 8 November 2026. Report: `03-research/report/main.tex` and its two included parts.

## Claims checked

I independently checked **47 distinct high-risk factual elements** across the six approved topics against opened original papers and official pages. The checks concern stated study settings, denominators, numerical results, methodological scope, current product descriptions, and policy wording; repeated uses of one fact were counted once.

| Primary source | Elements checked | Result |
| --- | ---: | --- |
| [Shao et al., STORM, NAACL 2024](https://aclanthology.org/2024.naacl-long.347.pdf), Table 6 and methods | 11 | Confirmed the Wikipedia-style task, 10 experienced editors, 20 article pairs, two raters per pair, 70.0% versus 45.0% organization-good ratings, $p=0.005$, 67.5% versus 57.5% coverage-good ratings, $p=0.084$, and identical 67.5% verifiability-good shares with $p=0.843$. The PDF correctly declines to infer orthopedic protocol validity. |
| [Rethlefsen et al., PRISMA-S](https://pmc.ncbi.nlm.nih.gov/articles/PMC7839230/) and [Hirt et al., TARCiS](https://eprints.whiterose.ac.uk/id/eprint/214348/8/Hirt_etal_BMJ_Guidances_On_Terminology_AAM.pdf) | 8 | Confirmed PRISMA-S as a 16-item **reporting** checklist, including database/platform, complete strategy and dates; TARCiS as evidence-guided citation-search guidance based on a four-round Delphi with 27 experts and ten recommendations. The report does not present either as proof of complete recall. |
| [Konet et al., *Research Synthesis Methods*](https://onlinelibrary.wiley.com/doi/abs/10.1002/jrsm.1732) | 6 | Confirmed ten articles, Claude 2's 151/157 correct fields, GPT-4 with a PDF plugin's 108/157, the plugin-parsing limitation, and 98.7%/100% selected-text secondary results. These are not attributed to Gemini Notebook or orthopedic papers. |
| [Mahmoudi et al., *JMIR AI*](https://pubmed.ncbi.nlm.nih.gov/40934529/) | 6 | Confirmed 60 human-coded elements, 420 queries across seven iterations, 43/60 final correct elements, and 28/30 explicit versus 15/30 subjective elements. The report retains the COVID-19 modeling-study setting. |
| [Stanford Agentic Reviewer technical overview](https://paperreview.ai/tech-overview) | 10 | Confirmed 300 ICLR 2025 submissions sampled, three withdrawn excluded, 150 training and 147 test papers, Spearman 0.41 human-to-human and 0.42 AI-to-human, and acceptance AUC 0.84 versus 0.75 with the source's non-equivalent comparison caveat. No orthopedic validity is inferred. |
| [Elsevier journal-selection guidance](https://www.elsevier.com/publishing/publish-in-a-journal/journal-selection) and [ICMJE AI use by authors](https://www.icmje.org/recommendations/browse/artificial-intelligence/ai-use-by-authors.html) | 6 | Confirmed Journal Finder's title-and-abstract matching description, the instruction to inspect journal scope and author guidance, AI-use disclosure, human responsibility, and the prohibition on listing AI tools as authors or citing generated text as a primary source. |

For repeatedly cited works in this sample, I also checked title, authors, year, and venue against the opened original landing page or PDF. The synthetic rehabilitation counts and matrix values were checked as arithmetic and remain clearly labeled illustrative.

## Corrections applied

- Replaced the truncated running title `Evidence-First Orthopedic Rese` with `Evidence-First AI Research` in `main.tex`. No factual-number or source-support correction was needed in the checked claims.

## Structure and visual review

- `check_report.py` **PASS** after the title edit and the later practical revision: 34 pages, eight sections, 300 citation calls, 51 references, five figures, 13 tables, eight takeaway boxes.
- The six approved topic sections appear in order and each ends with a takeaway box. No `TODO`, missing glyph, undefined citation, or overfull box above the skill threshold was found.
- Independently inspected rendered pages 7, 22, and 31 (a conceptual figure, manuscript-audit figure, and bibliography) before revision, then rendered and inspected revised pages 5–6 containing the new platform map and worked exercise. Text and labels are legible and there is no overlap. The writer had inspected every figure and table page before handoff.

The later user-requested practical revision added a nine-platform tool-to-task table and one end-to-end synthetic TKA rehabilitation exercise. New tool descriptions were checked against opened official STORM, Consensus, ResearchRabbit, Google Gemini Notebook, Obsidian, and Elsevier pages; Connected Papers' accessible official page remained a JavaScript shell, so the table explicitly leaves its graph method unverified. The Stanford Agentic Reviewer role was already checked against its technical overview above. The exercise is labelled unexecuted and does not invent search yields or outcomes.

## Remaining UNVERIFIED

- Connected Papers' current graph construction and complete-retrieval performance were not established by its readable official documentation.
- The illustrative PubMed query was not executed or peer-reviewed, and no retrieval count or recall estimate is claimed.
- Direct orthopedic validation of STORM, Gemini Notebook extraction, Obsidian as clinical data capture, and Stanford Agentic Reviewer was not found; these are described as tools or proposed supervised workflows.
- The current full JBJS research-article AI policy and live Journal Finder app could not be read. The report separates the dated 2023 orthopedic editorial from current policy and avoids live ranking or fee claims.
- A real target journal, manuscript, clinical dataset, and local institutional approval route were not specified.

## Issues needing user decision

None to complete this report. A later live submission requires the authors to select a journal and verify that journal's current policy and article-specific requirements.
