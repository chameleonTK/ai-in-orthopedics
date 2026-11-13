# Responsible AI Across the Orthopedic AI Ladder — Outline

Status: approved
Language: en | Audience: technical readers new to the field, especially orthopedic surgeons | Depth: comprehensive | Date: 2026-11-08

The six section topics and their order follow the user-approved `07-responsible-ai/topics.md`. Target 25–35 body pages, 35–55 verified references, and 10–14 figures or tables. The six substantial sections may have several long subsections. This report uses the shared `_shared/latex/rr.sty` style.

## Research questions

1. What patient information can identify someone directly or indirectly when text, images, or metadata are sent to AI tools?
2. How can an orthopedic clinician establish whether an AI-generated clinical or research claim is supported by an original source?
3. Which human review and approval steps reduce the risk of over-reliance as AI gains autonomy?
4. How do clinical, research, authorship, consent, and ethics-review responsibilities remain assigned to people and institutions?
5. Which requirements come from Thai PDPA law, and which require local institutional policy or a particular product's contract and settings?
6. How can the five-part safety rail be applied consistently to all six levels of the AI ladder?

## Topics

### 1. Privacy before prompting: identifiable patient information, imaging and metadata, de-identification limits, synthetic cases, and aggregate data. [group a]

- Classify identifiers in notes, operative and discharge records, radiographs and other images, and metadata; distinguish a removed name from a genuinely assessed re-identification risk.
- Explain DICOM attribute and pixel-data de-identification, residual risks, and review of image overlays; use synthetic orthopedic examples only.
- Compare data minimization, synthetic cases, anonymous summaries, and aggregates for low-risk teaching or prototyping, without implying that these automatically satisfy every legal or institutional requirement.
- Map any proposed upload to the data controller, recipient, purpose, access rights, retention, and organizational approval before discussing product-specific settings.
- Key sources: [Thai Personal Data Protection Act, B.E. 2562 (Government Gazette)](https://ratchakitcha.soc.go.th/documents/17082307.pdf); [DICOM PS3.15, Attribute Confidentiality Profiles](https://dicom.nema.org/Medical/Dicom/current/output/chtml/part15/chapter_E.html); [WHO, Ethics and governance of AI for health: large multi-modal models](https://www.who.int/publications/b/70584).
- Expected visuals: identifier and residual-risk matrix for synthetic notes/images; DICOM text–metadata–pixel inspection workflow.

### 2. Evidence before answers: source verification, citation checking, unsupported claims, and uncertainty. [group a]

- Separate model output from evidence and classify claims by type: bibliographic, numerical, guideline, interpretive, or patient-relevant.
- Verify that each cited paper or guideline exists, is correctly described, and supports the precise claim; check population, outcome, recommendation strength, and publication date.
- Explain how uncertainty and missing evidence should be recorded, including when to remove a claim instead of treating AI self-review as independent validation.
- Use original studies of fabricated medical references as evidence of a failure mode, with their model versions, test prompts, and samples stated explicitly.
- Key sources: [Gravel et al., Learning to Fake It](https://pubmed.ncbi.nlm.nih.gov/40206627/); [Bhattacharyya et al., High Rates of Fabricated and Inaccurate References](https://pubmed.ncbi.nlm.nih.gov/37337480/); [ICMJE, Use of AI by Authors](https://www.icmje.org/recommendations/browse/artificial-intelligence/ai-use-by-authors.html).
- Expected visuals: claim-to-primary-source audit flow; example evidence ledger with supported, unsupported, and uncertain synthetic claims.

### 3. Human oversight and automation bias: think, compare, verify, decide; approval proportional to autonomy and impact. [group b]

- Define automation bias and distinguish model accuracy from clinician-with-AI performance, workflow effects, and patient outcomes.
- Examine original clinical decision-support experiments and physician-with-LLM studies, noting their non-orthopedic settings when applicable.
- Turn “think → compare → verify → decide” into an explicit review procedure with escalation points for drafts, file changes, publication, and clinical use; label it a proposed safeguard rather than a validated intervention.
- Specify who can accept, correct, override, or stop an AI output and how the reason is documented.
- Key sources: [Kücking et al., Automation Bias in AI-Decision Support](https://pubmed.ncbi.nlm.nih.gov/39234734/); [Goh et al., Large Language Model Influence on Diagnostic Reasoning](https://pubmed.ncbi.nlm.nih.gov/39466245/); [WHO, Guidance on large multi-modal models](https://www.who.int/publications/b/70584); [NIST AI RMF Core](https://airc.nist.gov/airmf-resources/airmf/5-sec-core/).
- Expected visuals: autonomy–impact–approval matrix; clinician-with-AI decision loop with override and escalation gates.

### 4. Accountability in patient care and research: clinician responsibility, authorship, IRB review, informed consent, and diagnosis. [group b]

- Separate responsibility for a clinical decision, research protocol, manuscript, and AI tool; name the human or institutional decision-maker for each.
- Explain AI-use disclosure and why an AI tool cannot satisfy medical-journal authorship and accountability requirements.
- Describe independent ethics-committee review and informed-consent duties for human-participant research, with legitimate exceptions handled only as the governing framework allows.
- Distinguish research ethics approval, data-governance permission, product validation, and clinical authorization as different controls.
- Key sources: [ICMJE, Defining the Role of Authors and Contributors](https://www.icmje.org/recommendations/browse/roles-and-responsibilities/defining-the-role-of-authors-and-contributors.html); [WMA Declaration of Helsinki, current 2024 edition](https://www.wma.net/what-we-do/medical-ethics/declaration-of-helsinki/); [WHO, AI-related health research: ethics review and oversight](https://www.who.int/publications/i/item/9789240124073).
- Expected visuals: responsibility matrix for clinician, researcher, ethics committee, institution, and tool provider; research-to-clinical authorization flow.

### 5. PDPA, ethics, and institutional governance for clinical and research use; separate legal requirements from local policy and product terms. [group c]

- Read the current Thai act and relevant subordinate rules directly; explain how health data, collection and disclosure, lawful bases, data-subject rights, security, and cross-border handling arise for a particular use case without assuming a universal legal basis.
- Separate the statute and official regulator guidance from hospital policy, ethics approval, journal policy, and a vendor's privacy or data-processing terms.
- Trace responsibility for a proposed orthopedic research use from clinical department to data controller, privacy/IT review, and ethics committee where applicable.
- Use a dated legal-source table and flag each point that needs institutional counsel or a current regulator interpretation.
- Key sources: [Thai Personal Data Protection Act, B.E. 2562 (Government Gazette)](https://ratchakitcha.soc.go.th/documents/17082307.pdf); [ETDA, official PDPA law and regulations collection](https://www.etda.or.th/th/Useful-Resource/law/pdpa.aspx); [WHO, AI-related health research: ethics review and oversight](https://www.who.int/publications/i/item/9789240124073); [NIST AI RMF 1.0](https://www.nist.gov/publications/artificial-intelligence-risk-management-framework-ai-rmf-10).
- Expected visuals: law–local policy–product terms boundary table; synthetic data-flow and authorization map.

### 6. A practical safety rail for all six levels: Privacy → Evidence → Verification → Human Oversight → Accountability. [group c]

- Apply the five checks to one synthetic example at each level, from asking a question through building a clinical model.
- State what changes with autonomy and consequence: input controls, evidence threshold, independent checking, approval authority, and audit record.
- Map the five-part rail to established risk-governance principles while identifying it as the source plan's teaching framework, not an externally validated standard.
- Close with a decision rule: select the least complex AI level that serves the clinical or research task and satisfies its controls.
- Key sources: [WHO, Ethics and governance of AI for health](https://www.who.int/publications/i/item/9789240029200); [WHO, Guidance on large multi-modal models](https://www.who.int/publications/b/70584); [NIST AI RMF Core](https://airc.nist.gov/airmf-resources/airmf/5-sec-core/).
- Expected visuals: six-level ladder with five-part safety rail; comparative control table across all six levels.

## Research groups

- **a — topics 1–2:** privacy, de-identification, and evidence verification.
- **b — topics 3–4:** automation bias, human oversight, and accountability.
- **c — topics 5–6:** Thai PDPA and institutional governance, then cross-level application.

## Out of scope

- Patient-specific diagnosis or treatment advice, real identifiable patient examples, and use of actual patient records with external AI services.
- A definitive legal opinion or a claim that any particular vendor or hospital workflow is PDPA-compliant.
- A full clinical-model development or regulatory-approval manual; the Level 6 report addresses development and evaluation.

## Source-thin areas and open decisions

- A name removed from an orthopedic image does not settle residual re-identification risk. Research must treat de-identification as context-dependent, including DICOM pixel and metadata checks.
- The exact five-part safety rail and “think → compare → verify → decide” sequence come from the supplied teaching plan. They should be presented as practical frameworks, not as proven outcome-improving clinical interventions.
- Thai PDPA implementing rules, local hospital permissions, and vendor terms are time-sensitive and use-case-specific. Research must verify current official instruments and leave institution-specific approval decisions to the relevant people.
- No user decision is required to proceed within the approved scope.
