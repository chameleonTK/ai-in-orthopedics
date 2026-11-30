# Public source checks, 2026-11-26

Baseline: 04-automate/report/main.pdf, especially Table 4 (printed page 13). Current original deck has 82 PDF pages; AUTOMATE is pages 41-51.

Live checked official references:

- https://www.anthropic.com/research/building-effective-agents : workflows follow predefined code paths; agents dynamically direct processes/tool use; begin with simplest solution.
- https://arxiv.org/abs/2210.03629 : ReAct interleaves reasoning and actions, updates action plans using observations. Conceptual schematic on slide is a teaching abstraction, not guaranteed implementation of every agent.
- https://arxiv.org/abs/2302.04761 : Toolformer learns API selection and arguments; source for tool-use concept.
- https://claude.com/resources/guides/claude-cowork-product-guide/product-overview : natural-language knowledge work, file access, connected apps, scheduled tasks.
- https://support.claude.com/en/articles/13854387-schedule-recurring-tasks-in-claude-cowork : recurring research/briefings; configured connectors, tools, skills and plugins. No claim that a local installation exists.
- https://www.remotion.dev/docs/agents/claude-code-plugin : Remotion Claude Code plugin helps create/edit video projects; no documented preconfigured scheduled Cowork integration. Keep visible qualification.
- https://openai.github.io/openai-agents-python/ : tools, handoffs, guardrails, sessions, tracing.
- https://openai.github.io/openai-agents-python/human_in_the_loop/ : tool approval and interruption/resumption mechanisms.
- https://openai.github.io/openai-agents-python/tracing/ : trace generation, tool calls, handoffs, guardrails, events; logs need data controls.
- https://pubmed.ncbi.nlm.nih.gov/38895747/ : Konet et al. abstract confirms ten articles, Claude 2 full-PDF 96.3%, GPT-4 with third-party parser/plugin 68.8%, differing parsing; selected-text figures 98.7% and 100%. Main comparison is not a controlled ranking of model capability.
- https://esskajournals.onlinelibrary.wiley.com/doi/10.1002/ksa.70412 : Vivekanantha et al. eight pediatric revision ACL studies x48 fields =384. GPT-5.2 and Gemini 3 Pro both fully correct315 (82%); at least one fully correct365 (95.1%); manual verification remains essential. Do not describe315/384 as either model's individual accuracy.
- https://www.who.int/publications/i/item/9789240029200 : health AI ethics/governance reference.
- https://nvlpubs.nist.gov/nistpubs/ai/NIST.AI.100-1.pdf : AI RMF1.0, January2023; governance roles, policies, responsibilities and monitoring.
- https://airc.nist.gov/airmf-resources/playbook/ : suggested activities across Govern/Map/Measure/Manage, not mandatory universal checklist.

Publisher DOI fetches failed for some references, so public abstract fallback was used:

- https://pubmed.ncbi.nlm.nih.gov/42168275/ and publisher search result for https://doi.org/10.1038/s41598-026-52928-3 confirm Williamson identity, 800 notes/74 procedure classes. Exact macro-F1 remains in report Table4 and can be checked in public abstract/fulltext.
- https://pubmed.ncbi.nlm.nih.gov/42159215/ confirms Vivekanantha screening identity, with GPT-5 used as third reviewer. Publisher fulltext https://esskajournals.onlinelibrary.wiley.com/doi/full/10.1002/ksa.70462 search result states selected PubMed-only corpus and verification/selection biases; not autonomous systematic review.
- https://pubmed.ncbi.nlm.nih.gov/41111869/ and https://assets.cureus.com/uploads/technical_report/pdf/408238/20251017-348143-rfw0pq.pdf confirm Frutuoso2025 is a proposed structured research workflow, with no empirical benchmark or demonstrated time savings.
- Gaube DOI fetch failed; report remains baseline until reviewer verifies public abstract. Do not add unverified details.

Illustrations: explicitly requested editable educational diagrams. Briefing video/tablet and source-review example are illustrative synthetic mock-ups, never screenshots of an actual configured run or evidence from the cited studies.

User confirmed scope: KEEP original pages41-42, insert all12 supplied slides in place of original pages43-51. New slides occupy43-54; original PROTOTYPE page52 becomes55. The additional checkpoint is explicitly requested by this scope choice. All unrelated source is retained byte-for-byte; downstream footer numbers necessarily advance by3. Expected full-deck count85.
