# AI in Orthopedics research plan

Status: **Complete on 2026-11-09. All seven research reports, source audits, and PDFs are finished. Levels 1–6 include practical tool maps and worked orthopedic examples.**

The source plan is `AI in Orthopedics.docx`. Its six-level ladder and separate Responsible AI safety rail define seven report topics. Each folder below is intended to contain **one comprehensive research report**; the numbered items in its `topics.md` are sections of that report, not separate reports.

| Folder | Report topic | PDF | Emphasis in source plan |
| --- | --- | --- | --- |
| [01-ask](01-ask/topics.md) | Asking AI effectively in orthopedic practice | [Report](01-ask/report/main.pdf) | Skim |
| [02-integrate](02-integrate/topics.md) | AI in existing productivity and visual tools | [Report](02-integrate/report/main.pdf) | Skim |
| [03-research](03-research/topics.md) | Evidence-first orthopedic research with AI | [Report](03-research/report/main.pdf) | Focus |
| [04-automate](04-automate/topics.md) | Agentic workflows with human oversight | [Report](04-automate/report/main.pdf) | Focus |
| [05-prototype](05-prototype/topics.md) | Building and checking orthopedic prototypes | [Report](05-prototype/report/main.pdf) | Skim |
| [06-develop](06-develop/topics.md) | Developing and evaluating clinical orthopedic AI | [Report](06-develop/report/main.pdf) | Skim |
| [07-responsible-ai](07-responsible-ai/topics.md) | Privacy, evidence, oversight, and accountability across all levels | [Report](07-responsible-ai/report/main.pdf) | Cross-cutting |

## Practical tool map

The source plan names platforms to illustrate the six levels. The examples below are starting tasks; each report distinguishes published use from a proposed exercise and states what a human must check.

| Level | Named tools or platforms | Example output to inspect |
| --- | --- | --- |
| 1 ASK | ChatGPT, Gemini, Claude | A source-checked journal-club question list, patient explanation, or resident teaching prompt. |
| 2 INTEGRATE | Google Docs, Sheets, Slides, Canva | A reviewed abstract draft, research table, conference slide, or rehabilitation-timeline layout. |
| 3 RESEARCH | STORM, Consensus, ResearchRabbit, Connected Papers, Gemini Notebook, Obsidian, Stanford Agentic Reviewer, Elsevier Journal Finder, plus PubMed and Scopus | A reproducible search, literature matrix, gap statement, manuscript audit, and journal-fit check. |
| 4 AUTOMATE | Claude Cowork and the OpenAI Agents SDK as a separate developer route | A source-linked extraction ledger or multi-file research packet with explicit human approval gates. |
| 5 PROTOTYPE | Claude Code, Google Colab, Google AI Studio, Lovable | A synthetic follow-up-date form or PROM scoring check with independent test fixtures. |
| 6 DEVELOP | BoneView in a published fracture workflow; MedGemma, MedSAM2/3, and the Medical ThaiLLM strand as research/developer examples | A fracture-review record, model evaluation, or segmentation draft with external and human-team checks. |

The introductory AI ladder, risk gradient, and final “right AI for the right problem” decision rule will appear in the introductions and conclusions of the relevant reports rather than an eighth report.

**Production settings:** English prose, technical readers new to the field, comprehensive depth. All seven reports use the research-report skill's single shared LaTeX style in `_shared/latex/`, yielding a consistent PDF design.

Each folder contains its report source (`report/main.tex`), bibliography (`report/refs.bib`), research notes (`report/research-notes.md`), and compiled PDF (`report/main.pdf`). Source checks and remaining evidence limits are documented in [Level 1](_research/validation-01-ask.md), [Level 2](_research/validation-02-integrate.md), [Level 3](_research/validation-03-research.md), [Level 4](_research/validation-04-automate.md), [Level 5](05-prototype/_research/validation-05-prototype.md), [Level 6](_research/validation-06-develop.md), and [Responsible AI](_research/validation-07-responsible-ai.md) validation records.
