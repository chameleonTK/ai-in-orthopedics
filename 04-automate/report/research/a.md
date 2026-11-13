# Level 4 — AUTOMATE, group A research notes

Scope: topics 1–2 of the approved outline; technical readers new to the field, especially orthopedic surgeons; comprehensive depth. All online sources below were accessed **2026-11-08**. Product claims are a dated snapshot. Examples are synthetic and contain no patient records. The published orthopedic studies mostly evaluate bounded extraction or screening components, not a general-purpose multi-step agent or an approved clinical product.

## Chatbots versus agents: goals, plans, subtasks, file access, tool use, actions, and progress checks

### Definitions and boundary cases

- A **chatbot** in this report is an LLM interface that returns a response to a prompt while the human controls which sources to supply and which action to take next. A multi-turn chat can be useful without being an agent. OpenAI's guide specifically excludes simple chatbots and single-turn LLM features from its agent definition when the model does not control workflow execution [@openai2026agents].
- A **deterministic workflow** has a developer-specified route through steps. It may call an LLM at each step, but code chooses the order and transitions. Anthropic contrasts this with an **agent**, for which the LLM dynamically chooses its process and tool use [@anthropic2024agents].
- An **agent** here is an LLM-centred system that pursues a stated goal by selecting tools and successive actions in response to observations, until it stops or hands control back. OpenAI identifies model, tools, and instructions as core components, and says an agent should recognize completion, correct errors where possible, and halt or transfer control on failure [@openai2026agents]. ReAct is a foundational demonstration of interleaving language-based reasoning, environment actions, and observations; it does not establish safety in medicine [@yao2023react].
- **Tool use alone is insufficient** to call a system an agent in the practical sense used here. Toolformer trained a language model to decide when and how to call individual APIs and incorporate their results, but the paper's principal experiments evaluated task-level tool calls rather than an independently governed, long-running work process [@schick2023toolformer]. Likewise, a scripted chain that calls search and summarization APIs remains a workflow if the model cannot redirect the path [@anthropic2024agents].
- These definitions are operational, not a claim that the field has a single accepted taxonomy. Anthropic notes that organizations use “agent” broadly, including for more prescriptive workflows [@anthropic2024agents]. The report should state its convention before discussing outcomes.

### Mechanism: goal to checked outcome

1. A human defines the **goal and scope**: the exact task, allowed sources, permitted folders or services, expected output, quality criteria, and prohibited actions. The harness supplies the model with instructions and a constrained tool set [@openai2026agents; @anthropic2024agents].
2. The model selects a **next step** from the current state: answer directly, use a read tool, call a computational tool, ask for missing information, or stop. ReAct demonstrates a thought–action–observation pattern; in its question-answering experiments, the tool space consisted of Wikipedia `search`, `lookup`, and `finish` actions rather than unrestricted browsing [@yao2023react].
3. The runtime executes an allowed tool call and returns a **structured observation**. A tool response is new evidence to inspect, not proof that a final answer is correct. In ReAct, observation feedback lets the model reformulate a search or adjust its plan [@yao2023react].
4. The agent updates its working state, **compares progress with the goal**, and chooses another action. Anthropic identifies environmental feedback, human checkpoints, and explicit stopping conditions, such as a maximum iteration count, as important controls [@anthropic2024agents].
5. A separate outcome check verifies the **artifact or external state**, not merely the agent's declaration that it is done. WebArena uses functional outcome checks against website state because multiple action sequences may lead to the same result [@zhou2024webarena]. In a literature matrix, the analogous check is whether every row maps to a source passage and whether the requested columns are populated or explicitly marked missing. That matrix check is a proposed application of the principle, not an evaluated orthopedic-agent protocol.

**Hand-reproducible miniature:** Give the agent a synthetic task: “From three open-access papers already supplied, create a table of study design, sample, primary outcome, and limitations. Do not search beyond these papers.” A fixed workflow always reads paper 1, 2, 3 in order and applies the same extraction prompt. An agent may notice that paper 2 is a protocol with no results, mark outcome as “not reported,” locate its methods section, and then continue to paper 3. The human checks the quoted source spans and final cells. The example illustrates control-flow differences; it is not evidence of accuracy [@anthropic2024agents; @konet2024extraction].

### Evidence and measured limitations

| Study and section | What was tested | Exact reported result | Interpretation and limit |
| --- | --- | --- | --- |
| ReAct, §§3.1–3.3 and Table 1 [@yao2023react] | Few-shot PaLM-540B prompting on HotpotQA and FEVER, with a small Wikipedia API; compared standard, chain-of-thought, acting-only, ReAct, and hybrid variants. | ReAct: **27.4** HotpotQA exact match and **60.9** FEVER accuracy; acting-only: **25.7** and **58.9**; CoT-SC: **33.4** and **60.4**. The ReAct→CoT-SC hybrid reached **35.1** HotpotQA exact match. | Adding retrieval action did not uniformly outperform reasoning-only on every task. The controlled environment was Wikipedia, not medical evidence retrieval. |
| ReAct, §4 and Tables 3–4 [@yao2023react] | ALFWorld text environment and WebShop purchasing benchmark using sparse reasoning plus actions. | ALFWorld best-of-six success: ReAct **71%**, Act **45%**. WebShop success: ReAct **40.0%**, Act **30.1%**, human **59.6%**. | The agent loop helped specific benchmark tasks but remained below human performance on WebShop. |
| Toolformer, §§2–4 [@schick2023toolformer] | GPT-J finetuned on text augmented with self-selected calls to calculator, QA, search, translation, and calendar APIs; zero-shot downstream tests. | The NeurIPS abstract reports improvements across several downstream tasks; §4 states that experiments also checked language-model perplexity and model-size effects. | Demonstrates learned tool selection, not a governed multi-step clinical workflow. Do not cite it as evidence of patient-care safety. |
| WebArena, §§2–5 and Table 2 [@zhou2024webarena] | **812** long-horizon examples across self-hosted e-commerce, forum, software, and content-management sites; success evaluated against resulting website state. | Best reported GPT-4 baseline success **14.41%** without the “unachievable” hint versus human **78.24%**; with chain-of-thought and the hint GPT-4 reached **11.70%**. | Agent success is sensitive to prompt configuration; this older benchmark baseline is not a current product ranking and does not test orthopedic workflows. |
| GAIA abstract [@mialon2024gaia] | **466** general assistant questions requiring reasoning, multimodal handling, browsing, and tools. | Original authors report **92%** for human respondents versus **15%** for GPT-4 with plugins on their evaluation. | A historical benchmark snapshot, not a current claim about frontier agents. |

The contrast between ReAct's gains in its restricted environments and WebArena's low completion rate on longer web tasks is not a contradiction: the tasks, tools, model configurations, and outcome measures differ [@yao2023react; @zhou2024webarena]. The report should avoid comparing those percentages as if they came from a common dataset. Anthropic's design guidance explicitly says flexible agents can increase cost and latency and compound errors; fixed workflows are preferable when paths can be specified reliably [@anthropic2024agents]. OpenAI likewise recommends evaluating a task before adding agent complexity and choosing models based on measured accuracy, latency, and cost [@openai2026agents].

### Common misconceptions

- “More steps means a better answer.” Each extra step creates opportunities for wrong retrieval, parsing, or action. WebArena's failure analysis includes premature stopping, repeated invalid actions, and exceeded step limits; its §5.1 reports that a GPT-4 agent with an “unachievable task” hint incorrectly deemed **54.9%** of feasible tasks impossible [@zhou2024webarena].
- “The agent's reasoning trace proves correctness.” ReAct traces improve visibility into actions and observations, but its own Table 2 records remaining reasoning and search failures [@yao2023react]. Correctness must be checked against sources and final state [@zhou2024webarena].
- “An agent can replace clinical reasoning.” None of ReAct, Toolformer, GAIA, or WebArena evaluated diagnosis or orthopedic patient outcomes [@yao2023react; @schick2023toolformer; @mialon2024gaia; @zhou2024webarena].
- “A tool-equipped model is necessarily an agent.” The controlling question is who chooses the workflow path and whether the system can respond to observations [@anthropic2024agents; @openai2026agents].

### Suggested visuals

1. **Three control-flow patterns**: chatbot (human chooses each next step), fixed workflow (code chooses next step), agent (model proposes next step within harness limits). Adapted from the definitions in [@anthropic2024agents; @openai2026agents]. Conceptual diagram; no performance claim.
2. **Agent loop with a human gate**: goal, plan, tool proposal, permission check, tool result, outcome check, repeat/stop. Adapted from [@yao2023react; @anthropic2024agents]. The gate is a report design recommendation, not a claim that ReAct implemented it.
3. **Historical benchmark table**: ReAct and WebArena conditions and metrics kept in separate rows with explicit datasets/configurations; use the exact values above and do not draw a single comparative ranking [@yao2023react; @zhou2024webarena].

```keytakeaways
- Agent = model-directed workflow plus tools and state.
- Tool access alone does not make a governed agent.
- Feedback guides the next action; output still needs checking.
- More autonomy can add latency, cost, and compounding errors.
- Benchmark gains do not establish clinical safety.
```

## Practical multi-step orthopedic research and administrative workflows; assess Claude Cowork as the source plan's example

### Evidence boundary and task selection

The orthopedic-specific literature located for this group evaluates **bounded components** of a research workflow: full-text screening, data extraction, literature-question answering, and clinical-note classification. These studies support designing supervised components; they do **not** validate autonomous end-to-end literature reviews, patient-record actions, or Claude Cowork in orthopedics [@vivekanantha2026screening; @vivekanantha2026dual; @degeofroy2026reviews; @williamson2026procedures]. A clinician-facing agent should therefore begin with a low-impact, synthetic or de-identified task and require source traceability and human review [@frutuoso2025workflow; @anthropic2024agents].

Candidate tasks that preserve this distinction:

1. **Journal-club evidence pack:** read a clinician-selected set of open-access articles; extract study design, population, outcomes, and limitations into a draft table; provide source locations and a list of uncertain entries. The clinician checks each included paper and every substantive claim. This is a synthetic workflow design grounded in the extraction evidence below, not an efficacy claim [@konet2024extraction; @vivekanantha2026dual].
2. **Full-text screening aid:** apply prespecified inclusion criteria to candidate papers, propose include/exclude with cited passages, then route disagreements or low-confidence cases to two human reviewers. Vivekanantha et al. tested GPT-5 as a *third reviewer* alongside two humans, rather than as their replacement [@vivekanantha2026screening].
3. **Research administrative checklist:** assemble a draft submission or meeting-preparation checklist from approved protocol and journal instructions, trace each item to its source, and leave submission or external communication to a human. Frutuoso's technical report proposes scope, audit-trail, expert quality-gate, disclosure, and privacy stages for LLM-assisted clinical research; it is a framework proposal rather than a trial of an autonomous agent [@frutuoso2025workflow].
4. **Registry data-curation component:** classify structured procedure labels from operative-note text only within an institutionally approved environment, then route difficult classes to an expert. Williamson et al. evaluated LLM classification on real orthopedic notes, but this is sensitive patient data; neither its results nor a vendor's general productivity features authorize use of public AI tools on local records [@williamson2026procedures; @anthropic2026coworksafe]. The Responsibility AI report should cover the full data-governance decision.

### Proposed workflow mechanism with concrete artifacts

For the **synthetic journal-club pack**, the following is a design example, not a documented deployment:

| Step | Allowed action and artifact | Check or stop rule | Basis |
| --- | --- | --- | --- |
| Scope | Clinician supplies three fictionalized, public papers and a question; agent receives read access only. Write a task manifest with paper IDs and requested fields. | Stop if source rights, task, or input set are unclear. | Fixed input and tool boundaries are consistent with agent-design guidance [@openai2026agents; @anthropic2024agents]. |
| Retrieve | Open each supplied source, record title/DOI and passages for methods/results. | Record missing or inaccessible full text; do not infer absent values. | PDF parsing can dominate extraction error [@konet2024extraction]. |
| Extract | Draft a row for design, population, intervention, comparator, outcomes, follow-up, and limitations. Preserve each field's source location. | Blank or “not reported” is permitted; every positive field needs a source span. | Orthopedic dual-LLM extraction study used prespecified fields and a human gold standard [@vivekanantha2026dual]. |
| Compare | Flag inconsistent denominators, conflicting interpretations, and absent outcomes. | Stop or request human input where source passages disagree. | Frutuoso's workflow includes documentation and expert quality gates [@frutuoso2025workflow]. |
| Deliver | Write draft matrix and a short uncertainty list; do not present treatment recommendations. | Clinician verifies against source papers before use. | Original extraction paper explicitly recommends human validation [@konet2024extraction]. |

A deterministic workflow may be adequate if the documents are uniform and the extraction schema is stable. Model-directed agent decisions become plausible when papers differ in structure, metadata is missing, or the agent needs to choose a retrieval path. This is an architectural inference from [@anthropic2024agents; @openai2026agents], **not** a measured comparison for the synthetic example. In either case the human must verify the output.

### Empirical evidence: what was measured

| Original study | Methods and sample | Result as reported by the source | What it does **not** establish |
| --- | --- | --- | --- |
| Konet et al. 2024, abstract [@konet2024extraction] | Browser versions of Claude 2 and GPT-4 extracted prespecified items from full PDFs of **10** published articles in an earlier review; GPT-4 required a third-party PDF plugin. | Claude 2 extraction accuracy **96.3%**, GPT-4 with plugin **68.8%**; selected-text secondary analysis **98.7%** and **100%**, respectively. Authors attributed most GPT-4 errors to plugin parsing and urged human validation. | Generalization to later models, all document types, and autonomous multi-step agents. The two LLMs were evaluated under differing ingestion paths. |
| Vivekanantha et al. 2026, abstract [@vivekanantha2026dual] | Two API-accessed LLMs extracted **48** fields from each of **8** pediatric revision-ACL studies, for **384** fields against a predefined human standard. | Both fully correct on **315/384 (82%)** fields; at least one fully correct on **365/384 (95.1%)**. The latter is an *either-model* ceiling for a human to adjudicate, not the accuracy of an automatic selector. Errors concentrated in complex surgical details. | That the model pair can select the correct answer without human review or reproduce an entire systematic review. Full text was not accessible through the source fetch in this pass; numbers are from PubMed abstract. |
| Vivekanantha et al. 2026, abstract [@vivekanantha2026screening] | GPT-5 screened **35**, **70**, and **146** full texts across three orthopedic topics, compared with an adjudicated standard, while two humans also screened. | Sensitivity **100%**, **93.3%**, and **93.3%** by topic; topic 2 accuracy **97.1%** and topic 3 **99.3%**. Authors note wide confidence intervals from small included-study counts. | Replacing dual human screening or removing a third adjudicator. Full text was not accessible through the source fetch in this pass; figures are from PubMed abstract. |
| de Geofroy et al. 2026, abstract [@degeofroy2026reviews] | Ten prior orthopedic systematic reviews served as a reference corpus; Consensus and SciSpace were compared for selected synthesis and bibliography tasks. | Reference concordance with gold-standard reviews was **41/947 (4.3%)** for SciSpace versus **14/882 (1.6%)** for Consensus, despite plausible narrative answers. | An exhaustive, reproducible review. The study also used a different tool and task setting than an autonomous agent; full methods/results were not accessible beyond the PubMed abstract. |
| Williamson et al. 2026, Methods/Results/Discussion [@williamson2026procedures] | **14** models classified **800** real orthopedic operative notes into **74** procedure classes against an expert annotator; one administrator also annotated. | Best reported model macro-F1 **0.624** against the expert, **0.10** higher than the administrator; only **one expert** and **one administrator** annotated the evaluation set. | Multi-institutional generalization or permission to process patient data in a consumer product. The paper is an information-extraction study, not a Cowork evaluation. |

The evidence has a useful tension. Bounded extraction can be accurate for some fields, yet source parsing, rare procedures, and reference retrieval remain failure points [@konet2024extraction; @vivekanantha2026dual; @williamson2026procedures; @degeofroy2026reviews]. The report should use this to motivate field-level provenance and adjudication. Avoid combining study percentages into a pooled accuracy: datasets, models, tasks, and denominators differ.

### Claude Cowork as a dated product example (verified 2026-11-08)

Anthropic's current product guide presents Cowork as a knowledge-work surface that can access connected local folders and cloud apps, coordinate subagents, and produce documents or spreadsheets [@anthropic2026coworkproduct]. Its support article describes multi-step tasks, direct local file access on desktop, browser actions, and a task plan that a user can steer [@anthropic2026coworkstart]. Those are **vendor capability descriptions**, not independent evidence of orthopedic research accuracy.

The same support material says current Cowork sessions run **in the cloud by default** on Anthropic infrastructure. Local files reached from a cloud session are accessed through the desktop app, limited to connected folders and permissions; material read from those folders is processed on Anthropic's servers in the cloud mode [@anthropic2026coworkarch; @anthropic2026coworksafe]. The architecture page also describes legacy local execution for certain existing desktop deployments, so the report must not claim *every* Cowork session runs in the cloud [@anthropic2026coworkarch]. This mode detail was checked on **2026-11-08** and should be refreshed during final validation.

Anthropic describes read and write tools separately and warns that write actions can have real-world effects. Its current getting-started page lists Manual, Auto, and Skip approval modes and says permanent file deletion requires explicit permission. Organizational settings may require fresh approval for permission-gated calls and restrict network access [@anthropic2026coworksafe; @anthropic2026coworkstart; @anthropic2026coworkarch]. This should be reported as product-specific behavior, not as a general rule for all agents. The report should also distinguish product controls from a hospital's authorization to process protected data.

**Suggested case vignette:** An orthopedic surgeon asks Cowork to read three public ACL rehabilitation research articles stored in a connected teaching folder and draft a journal-club comparison table. Describe the *possible* sequence—plan, read, extract, produce draft, clinician checks citations—based on vendor functionality, while making clear that no deployment was tested and no patient data entered the task [@anthropic2026coworkproduct; @anthropic2026coworkstart; @konet2024extraction]. The illustrative result should show an unresolved field rather than inventing a clinical finding.

### Common misconceptions and trade-offs

- “Product feature = clinical validation.” Cowork's official pages describe file and app actions; none of those pages reports a clinical trial showing better orthopedic outcomes [@anthropic2026coworkproduct; @anthropic2026coworkstart]. The orthopedic studies above evaluate separate models and bounded tasks, not Cowork [@vivekanantha2026dual; @vivekanantha2026screening; @williamson2026procedures].
- “Two agreeing models remove review.” The **82%** both-correct proportion in the dual-model extraction study implies that agreement can still coexist with shared error. The published abstract reports **95.1%** as at-least-one-correct, which requires an external adjudicator to identify the correct one [@vivekanantha2026dual].
- “Plausible narrative synthesis means a systematic search.” de Geofroy et al. report low reference concordance despite fluent outputs; trace references against the actual inclusion process [@degeofroy2026reviews].
- “Cloud isolation means local files stay local.” Anthropic states that connected local files opened by a cloud session are processed on its servers; the isolation description concerns execution boundaries, not a blanket prohibition on data flow [@anthropic2026coworkarch; @anthropic2026coworksafe].
- “Administrative work is automatically low risk.” A draft checklist can be low impact, but edits to real records, external submission, or file deletion need separate authorization and governance. Anthropic's own safety page distinguishes read from write tools [@anthropic2026coworksafe]. Group B develops the risk controls.

### Suggested visuals

1. **Synthetic evidence-pack workflow**: input manifest → source retrieval → extraction cells with source spans → discrepancy queue → clinician sign-off. Label every node illustrative; adapted from [@frutuoso2025workflow; @konet2024extraction; @vivekanantha2026dual].
2. **Evidence boundary table**: bounded screening, extraction, bibliography matching, and operative-note coding, with study sample, observed metric, and “not validated” column using the exact values above [@vivekanantha2026screening; @vivekanantha2026dual; @degeofroy2026reviews; @williamson2026procedures].
3. **Cowork control map**: cloud session, desktop bridge, connected folders, external apps, and human approval gate. Product-specific and dated 2026-11-08; adapted from [@anthropic2026coworkarch; @anthropic2026coworksafe].

```keytakeaways
- Start with bounded, reviewable research tasks.
- Each extracted field needs source provenance.
- Orthopedic studies evaluate components, not autonomous care.
- Product capability does not establish clinical validity.
- Cloud mode may process connected local files remotely.
- Human adjudication remains necessary for disputed evidence.
```

## Open questions / UNVERIFIED claims

- No retrieved original study directly tested Claude Cowork in an orthopedic department or measured patient, research-quality, or administrative outcomes from a complete Cowork workflow. Do not infer such validation from vendor examples.
- The PubMed abstracts for Vivekanantha's dual-model and third-reviewer studies were opened; the PMC full-text pages presented access challenges in this pass. Treat detailed protocols not stated in those abstracts as **UNVERIFIED** until a researcher can read the full papers. The reported abstract numbers themselves were checked.
- The de Geofroy 2026 full text was not accessible through this source fetch; only PubMed abstract-level methods and results are verified. Do not assert additional subgroup analyses or workflow details.
- Institution-specific permissions, patient-data processing agreements, and local IRB decisions are outside these sources and must be established by the organization. Cowork vendor documentation does not resolve them.
