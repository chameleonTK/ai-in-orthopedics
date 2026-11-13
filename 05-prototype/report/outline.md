# Building and Checking Orthopedic Prototypes — Outline

Status: approved
Language: en | Audience: technical readers new to the field, especially orthopedic surgeons | Depth: comprehensive | Date: 2026-11-08

The user approved the six-topic folder plan on 2026-11-08. Keep the six topics below in this order. Target 25–35 body pages, 35–55 primary references, and 10–14 figures or tables. Examples are synthetic and do not imply clinical endorsement. Product descriptions and regulatory guidance are time-sensitive and must be checked again during validation.

## Research questions

1. What can an orthopedic surgeon reasonably create with AI-assisted prototyping tools, and what does each tool actually provide?
2. How should a clinician translate a workflow problem into testable requirements and iterate on an AI-generated prototype?
3. Which proposed orthopedic workflow and research tools have a plausible low-risk prototype scope?
4. How can a score or PROM prototype preserve the authoritative instrument definition and scoring rules?
5. What evidence is needed to verify logic, safety, usability, security, and clinical validity?
6. What changes when a prototype is handed to an engineering team for possible clinical use?

## Topics

### 1. AI-assisted prototyping and “vibe coding”: the roles of Claude Code, Google Colab, Google AI Studio, and Lovable. [group a]
- Define AI-assisted coding and prototyping without treating generated code as verified software.
- Compare the actual editing and execution surfaces of the four named tools; verify current capabilities and data terms as of the access date.
- Distinguish a local or notebook experiment from a hosted application and identify where access to real data would change the risk.
- Key sources: [Claude Code overview](https://code.claude.com/docs/en/overview); [Google Colab FAQ](https://research.google.com/colaboratory/faq.html); [Google AI Studio Build mode](https://ai.google.dev/gemini-api/docs/aistudio-build-mode); [Lovable welcome](https://docs.lovable.dev/introduction/welcome).
- Expected visual: comparison table of each tool's primary workflow, output, review surface, and data boundary.

### 2. The describe–generate–test–refine loop, with requirements and acceptance checks set by clinicians. [group a]
- Start with intended users, setting, input, output, failure modes, and explicit non-goals.
- Convert a synthetic orthopedic task into acceptance examples before generating code; inspect code and test results after each revision.
- Separate functional correctness, clinical correctness, and usability; record changes and unresolved errors.
- Key sources: [Claude Code best practices](https://code.claude.com/docs/en/best-practices); [Google AI Studio Build mode](https://ai.google.dev/gemini-api/docs/aistudio-build-mode); [NIST Secure Software Development Framework](https://csrc.nist.gov/projects/ssdf).
- Expected visual: requirements-to-test traceability diagram for one synthetic example.

### 3. Orthopedic workflow prototypes: pre-operative checklist, rehabilitation countdown, follow-up scheduler, resident quiz, and journal-club generator. [group a]
- Map each source-plan example to users, workflow inputs, outputs, and a narrowly defined prototype question.
- Distinguish administrative or educational aids from tools whose output could steer treatment or patient behavior.
- Choose one running synthetic workflow example and identify human review at each handoff.
- Key sources: [AAOS PROMs tools and resources](https://www.aaos.org/quality/research-resources/patient-reported-outcome-measures/tools-and-resources/); [AHRQ clinical decision support implementation manual](https://www.ahrq.gov/evidencenow/tools/cds-implementation.html); [FDA clinical decision support software guidance](https://www.fda.gov/regulatory-information/search-fda-guidance-documents/clinical-decision-support-software).
- Expected visual: use-case matrix showing proposed output, intended user, review point, and plausible consequence of error.

### 4. Calculation and research prototypes: clinical scores, PROM scoring, risk screening, CRFs, and research dashboards. [group b]
- Trace every calculation to an authoritative instrument, paper, or specification, including version, units, missing data, and permissible input range.
- Use an orthopedic PROM as a worked *synthetic* scoring example; keep licensed instruments and any clinical cutoff outside the prototype unless authorized and sourced.
- Define CRF fields, data provenance, dashboard aggregation, and research-only boundaries.
- Key sources: [AAOS preferred orthopedic PROMs by subspecialty](https://www.aaos.org/quality/research-resources/patient-reported-outcome-measures/performance-measures-by-orthopaedic-subspecialty/); [HealthMeasures PROMIS scoring manuals](https://healthmeasures.net/implement/scoring/manual-scoring-resources/promis-scoring-manuals/); [FDA clinical decision support software guidance](https://www.fda.gov/regulatory-information/search-fda-guidance-documents/clinical-decision-support-software).
- Expected visual: scoring traceability table from source definition to implementation and test cases.

### 5. Prototype verification: formulas, logic, edge cases, security, usability, clinical validity, and error handling. [group b]
- Define verification versus validation and show tests for normal inputs, boundary values, missing fields, conflicting data, and unsafe output.
- Evaluate whether intended users can understand and safely act on the result; include security and access checks proportional to prototype scope.
- Separate analytical performance from clinical evidence and explicitly state what a prototype has not established.
- Key sources: [FDA device software documentation guidance](https://www.fda.gov/regulatory-information/search-fda-guidance-documents/content-premarket-submissions-device-software-functions); [FDA human factors and usability guidance](https://www.fda.gov/regulatory-information/search-fda-guidance-documents/applying-human-factors-and-usability-engineering-medical-devices); [NIST Secure Software Development Framework](https://csrc.nist.gov/projects/ssdf).
- Expected visual: layered verification matrix with failure examples and required evidence.

### 6. Handoff from prototype to a clinical product with IT and software engineering review. [group b]
- Define a handoff package: intended use, specifications, source and license inventory, code, test evidence, risk log, data flows, and outstanding decisions.
- Explain clinician, engineering, IT/security, and governance responsibilities without assuming a particular institution's approval path.
- Describe how intended use changes the applicable validation and regulatory questions; use US FDA materials only as a labelled example, not as Thai law.
- Key sources: [FDA clinical decision support software guidance](https://www.fda.gov/regulatory-information/search-fda-guidance-documents/clinical-decision-support-software); [FDA device software documentation guidance](https://www.fda.gov/regulatory-information/search-fda-guidance-documents/content-premarket-submissions-device-software-functions); [NIST Secure Software Development Framework](https://csrc.nist.gov/projects/ssdf).
- Expected visual: prototype-to-product decision and handoff diagram with evidence gates.

## Research groups

- **a:** Topics 1–3 — tools, build loop, and workflow examples.
- **b:** Topics 4–6 — calculations and research tools, verification, and production handoff.

## Out of scope

- Building or releasing software for patient care, assessing an actual hospital's systems, or using identifiable patient data.
- Endorsing any clinical score, threshold, prototype, or AI-generated calculation without source and validation evidence.
- A definitive statement of Thai device classification or institutional policy without the relevant primary authority.

## Source-thin or open areas

- Direct clinical-outcome studies of rapid AI-generated orthopedic workflow prototypes appear sparse; treat the examples as candidate concepts, not demonstrated benefits.
- Tool capabilities and data terms change quickly and need re-verification before publication.
- The source plan's “Sepsis Score” example is underspecified; the researcher must identify an authoritative named score before discussing its formula, or omit it.
