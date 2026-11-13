# Agentic Workflows with Human Oversight — Outline

Status: approved
Language: en | Audience: technical readers new to the field, especially orthopedic surgeons | Depth: comprehensive | Date: 2026-11-08

The user approved the five topics in `../topics.md` in this order. This report expands them as subsections. Target: 25–35 body pages, 35–55 primary references, 10–14 figures or tables, and at least one Key Takeaways box per section. Groups A and B divide the evidence work; Responsible AI is addressed here for action controls and cross-referenced conceptually, not repeated as a full seventh-report treatment.

## Research questions

1. What distinguishes an agent from a chatbot and from a fixed workflow, and when does tool use add value?
2. Which multi-step orthopedic research or administrative tasks can be scoped as agent workflows without treating output as a clinical decision?
3. Where should human review, approval, and error recovery occur before an agent changes records or takes other consequential actions?
4. How should an agent's permissions and oversight change as its capability, autonomy, and potential impact rise?
5. What does an operational harness enforce, and what governance evidence must an institution retain?

## Topics

### 1. Chatbots versus agents: goals, plans, subtasks, file access, tool use, actions, and progress checks   [group A]
- Define chatbot, deterministic workflow, and agent by control flow and ability to choose tools and next steps; avoid treating every multi-turn prompt as an agent.
- Explain the goal → plan → action → observation → reassessment loop, tool schemas, state, termination, and retry limits.
- Compare useful performance with cost, latency, error propagation, and the need for environmental feedback.
- Key sources: ReAct original paper, https://arxiv.org/abs/2210.03629 ; Anthropic, Building effective agents, https://www.anthropic.com/research/building-effective-agents ; OpenAI, A practical guide to building agents, https://openai.com/business/guides-and-resources/a-practical-guide-to-building-ai-agents/
- Expected visual: chatbot, fixed workflow, and agent control-flow comparison; an agent loop diagram.

### 2. Practical multi-step orthopedic research and administrative workflows; assess Claude Cowork as the source plan's example   [group A]
- Develop synthetic examples such as organizing de-identified journal-club papers, extracting evidence into a review table, and drafting an administrative checklist; distinguish examples from validated deployments.
- Specify input boundaries, intermediate artifacts, source tracing, output review, and stopping conditions for each workflow.
- Describe Claude Cowork only as a current vendor example; check product features, execution location, file permissions, and terms against official documentation as of the research date.
- Key sources: Anthropic, Building effective agents, https://www.anthropic.com/research/building-effective-agents ; Claude Cowork product guide, https://claude.com/resources/guides/claude-cowork-product-guide/product-overview ; Claude Cowork architecture overview, https://support.claude.com/en/articles/14479288-claude-cowork-architecture-overview ; Frutuoso et al., LLM-assisted clinical-trials workflow, https://pubmed.ncbi.nlm.nih.gov/41111869/
- Expected visual: synthetic orthopedic evidence-review workflow with input, tool actions, artifacts, and clinician review gates; product-claim verification table.

### 3. Human-in-the-loop design: review points, approval before consequential actions, and recovery from errors   [group B]
- Separate read, draft, modify, transmit, publish, and clinical action by side effect and reversibility.
- Design explicit review gates for source quality, proposed edits, external communication, and patient-related decisions; show escalation after uncertainty or repeated failure.
- Explain audit trails, interruption/resume, human correction, and evaluation of the combined human–agent process.
- Key sources: OpenAI, A practical guide to building agents, https://openai.com/business/guides-and-resources/a-practical-guide-to-building-ai-agents/ ; OpenAI, Guardrails and human review, https://developers.openai.com/api/docs/guides/agents/guardrails-approvals ; NIST AI RMF Core, https://airc.nist.gov/airmf-resources/airmf/5-sec-core/ ; Frutuoso et al., LLM-assisted clinical-trials workflow, https://pubmed.ncbi.nlm.nih.gov/41111869/
- Expected visual: approval-gate decision flow and action/reviewer matrix.

### 4. The capability–autonomy–risk gradient: reading, drafting, file modification, publication, and clinical action   [group B]
- Apply the source plan's risk gradient to concrete action types, data sensitivity, failure impact, scale, and reversibility; label the resulting matrix as a proposed teaching framework.
- Examine indirect prompt injection and excessive agency when agents process retrieved papers, files, pages, and tool output.
- Pair higher-risk tools with least privilege, constrained action spaces, sandboxing, confirmation, and monitoring.
- Key sources: OWASP, Excessive Agency, https://genai.owasp.org/llmrisk/llm062025-excessive-agency/ ; OWASP, Prompt Injection, https://genai.owasp.org/llmrisk/llm01-prompt-injection/ ; NIST AI RMF Core, https://airc.nist.gov/airmf-resources/airmf/5-sec-core/ ; Anthropic, Building effective agents, https://www.anthropic.com/research/building-effective-agents
- Expected visual: risk-by-action matrix with illustrative approval and permission controls; attack path from untrusted paper text to tool call.

### 5. Agent harness and governance: permissions, logging, traceability, data boundaries, and responsibility in clinical research   [group B]
- Define the harness as the runtime controls around an agent: tool access, permissions, execution isolation, logs, error handling, evaluations, and approval enforcement.
- Distinguish technical controls from institutional governance: purpose, authorized users, data handling, validation, monitoring, incident response, and accountable owner.
- Apply a traceable, synthetic clinical-research workflow to show what must be recorded for reproducibility and human accountability; do not infer local hospital policy.
- Key sources: NIST AI RMF 1.0, https://nvlpubs.nist.gov/nistpubs/ai/NIST.AI.100-1.pdf ; NIST AI RMF Core, https://airc.nist.gov/airmf-resources/airmf/5-sec-core/ ; OWASP, Excessive Agency, https://genai.owasp.org/llmrisk/llm062025-excessive-agency/ ; Frutuoso et al., LLM-assisted clinical-trials workflow, https://pubmed.ncbi.nlm.nih.gov/41111869/
- Expected visual: two-layer harness/governance diagram; minimum audit-record checklist table.

## Source-thin areas and open decisions

- Empirical evidence for orthopedic-specific, multi-step agents in routine research administration appears thinner than general agent-design guidance; the report should keep synthetic workflows clearly illustrative.
- Claude Cowork capabilities, execution architecture, permissions, and data terms are time-sensitive and require fresh verification during research and validation.
- Institution-specific approval thresholds and patient-data rules cannot be inferred from NIST, OWASP, or vendor documentation; describe a decision framework and identify local policy as a separate input.

## Out of scope

- Deploying an agent into an electronic health record or granting it clinical-action permissions.
- Presenting a general-purpose agent or Claude Cowork as a validated orthopedic clinical device.
- Repeating the full privacy, PDPA, and professional-accountability analysis assigned to the Responsible AI report.
