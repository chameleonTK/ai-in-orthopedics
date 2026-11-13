# Asking AI Effectively in Orthopedic Practice — Outline

Status: approved
Language: en | Audience: technical readers new to the field, especially orthopedic surgeons | Depth: comprehensive | Date: 2026-11-08

The five section topics and their order follow the user-approved `01-ask/topics.md`. The comprehensive report should target 25–35 body pages, 35–55 verified references, and 10–14 figures or tables across these five substantive sections. Each section may have several long subsections. The report will use the shared `_shared/latex/rr.sty` style.

## Research questions

1. Which immediate orthopedic communication, teaching, and academic tasks can conversational AI support, and what has actually been evaluated?
2. How should prompts state task, context, evidence boundary, format, and uncertainty for useful, checkable output?
3. When does splitting a task into extraction, comparison, critique, and verification improve the workflow, and what remains unproven in orthopedics?
4. How can a resident use AI without yielding independent clinical reasoning or judgment?
5. How should a surgeon trace an AI-generated claim or citation to an original paper or guideline before using it?

## Topics

### 1. Practical orthopedic uses: unfamiliar concepts, guidelines, treatment comparisons, journal clubs, case conferences, checklists, teaching, and patient explanations. [group a]

- Map each proposed use to its intended output, likely benefit, and required clinician review; separate evaluated applications from illustrative workflows.
- Examine original orthopedic studies of clinical-letter drafting, management-plan suggestions, educational questions, and patient materials, including their samples and limitations.
- Compare informational quality, readability, factual accuracy, omissions, and audience comprehension; do not infer clinical safety from examination performance.
- Use a synthetic orthopedic case as a running example for journal-club, case-conference, checklist, and patient-explanation drafts.
- Key sources: [Application of generative language models to orthopaedic practice](https://pubmed.ncbi.nlm.nih.gov/38485486/); [Evaluation of ChatGPT-4o as a Patient Information Tool for Common Orthopaedic Surgeries](https://pubmed.ncbi.nlm.nih.gov/41411518/); [A Blinded Analysis of Quality and Fidelity in Orthopaedic Patient Education Materials Simplified by ChatGPT and Humans](https://pubmed.ncbi.nlm.nih.gov/41747019/); [Integrating ChatGPT in Orthopedic Education for Medical Undergraduates: Randomized Controlled Trial](https://pubmed.ncbi.nlm.nih.gov/39163598/).
- Expected visuals: orthopedic task-to-output-and-review matrix; evidence-quality table comparing the original studies; synthetic patient-explanation workflow.

### 2. Prompt design for clinical and academic questions: task, context, constraints, output format, and uncertainty. [group a]

- Define a prompt as an instruction to a model and distinguish prompt clarity from evidence quality or model validity.
- Build a reusable prompt template with the clinical or academic task, allowed context, explicit evidence boundary, output schema, uncertainty statement, and review checks.
- Explain when examples and reference text help, and why guidance differs among model families and versions.
- Test the template conceptually against a synthetic guideline-summary and abstract-editing request; avoid claiming one prompt works universally.
- Key sources: [OpenAI Prompt engineering](https://developers.openai.com/api/docs/guides/prompt-engineering); [OpenAI Reasoning best practices](https://developers.openai.com/api/docs/guides/reasoning-best-practices); [Application of generative language models to orthopaedic practice](https://pubmed.ncbi.nlm.nih.gov/38485486/).
- Expected visuals: annotated prompt anatomy; example input/output review rubric.

### 3. Prompt chaining: define the question, extract information, compare, critique, verify, and reach a human conclusion. [group b]

- Define prompt chaining as a sequence of bounded transformations with intermediate artifacts and review points.
- Work through the approved sequence on a synthetic comparison of treatment options, showing what the model receives and what the clinician checks at each step.
- Distinguish a useful workflow pattern from a validated clinical intervention; identify error propagation and context-loss risks.
- Explain independent verification against original sources, rather than treating an AI self-check as sufficient.
- Key sources: [OpenAI Optimizing LLM Accuracy](https://developers.openai.com/api/docs/guides/optimizing-llm-accuracy); [Chain-of-Verification Reduces Hallucination in Large Language Models](https://arxiv.org/abs/2309.11495); [OpenAI Prompt engineering](https://developers.openai.com/api/docs/guides/prompt-engineering).
- Expected visuals: six-stage chain with human review gates; error-propagation table.

### 4. Preserving clinical reasoning in resident education: think first, challenge AI, check evidence, and decide independently. [group b]

- Describe the clinician-first sequence and the educational objectives it aims to preserve; keep pedagogy separate from claims of measured outcome.
- Examine orthopedic teaching studies and their limits, including distinctions among knowledge tests, writing quality, independent reasoning, and patient care.
- Compare physician-with-LLM trial results with standalone model performance; avoid extrapolating non-orthopedic vignettes to orthopedic practice without qualification.
- Propose faculty-supervised exercises using initial answer, AI challenge, evidence check, and final independent rationale on synthetic cases.
- Key sources: [Integrating ChatGPT in Orthopedic Education for Medical Undergraduates](https://pubmed.ncbi.nlm.nih.gov/39163598/); [The impact of ChatGPT on orthopedic residents' scientific writing](https://pubmed.ncbi.nlm.nih.gov/40703846/); [Large Language Model Influence on Diagnostic Reasoning: A Randomized Clinical Trial](https://pubmed.ncbi.nlm.nih.gov/39466245/); [Utility of ChatGPT as a preparation tool for the Orthopaedic In-Training Examination](https://pubmed.ncbi.nlm.nih.gov/39749288/).
- Expected visuals: resident-and-supervisor learning loop; evidence table separating test performance from reasoning and care outcomes.

### 5. AI output as a starting point rather than a source: locate important claims and check original guidelines and papers. [group b]

- Classify generated statements as factual, interpretive, numerical, citation-bearing, or decision-relevant, with a corresponding check.
- Trace each citation to a real publication, confirm bibliographic identity and whether it supports the stated claim, and record uncertainty.
- Show how to verify a guideline summary against the issuing organization's original guideline, including population, recommendation strength, and date.
- Demonstrate a claim audit on synthetic orthopedic text and distinguish a plausible citation from a verified source.
- Key sources: [Learning to Fake It: Limited Responses and Fabricated References Provided by ChatGPT for Medical Questions](https://pubmed.ncbi.nlm.nih.gov/40206627/); [High Rates of Fabricated and Inaccurate References in ChatGPT-Generated Medical Content](https://pubmed.ncbi.nlm.nih.gov/37337480/); [Chain-of-Verification Reduces Hallucination in Large Language Models](https://arxiv.org/abs/2309.11495); [Evaluation of ChatGPT-4o as a Patient Information Tool for Common Orthopaedic Surgeries](https://pubmed.ncbi.nlm.nih.gov/41411518/).
- Expected visuals: source-verification flowchart; claim-to-source audit table; examples of supported versus unsupported inferences.

## Research groups

- **a — topics 1–2:** orthopedic uses and prompt design.
- **b — topics 3–5:** prompt chaining, resident reasoning, and source verification.

## Out of scope

- No use of identifiable patient data, no patient-specific treatment recommendation, and no assessment of an AI system as a validated medical device.
- Product integrations, autonomous agents, software prototyping, and model development belong to Levels 2–6.
- Privacy, PDPA, institutional approval, and broad accountability are addressed systematically in the separate Responsible AI report, with concise cross-references here.

## Source-thin areas and open decisions

- Direct evidence for AI-assisted orthopedic **journal clubs and case conferences** may be thin; treat these as workflow examples unless original evaluations are found.
- The six-step **prompt-chaining sequence in orthopedics** is an instructional design from the supplied plan, not an established clinical intervention; evaluate component evidence and label the full sequence as proposed.
- **Think first, then ask AI** as a resident-training method needs direct outcome evidence; distinguish measured outcomes from a recommended teaching safeguard.
- No user decision is required for the approved scope. If source evidence does not support a specific application, omit its efficacy claim while preserving the topic as an example.
