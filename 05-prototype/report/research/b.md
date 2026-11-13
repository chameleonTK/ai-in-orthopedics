# Level 5 PROTOTYPE — Group b research notes

Scope: topics 4–6 of the approved outline. Audience: orthopedic surgeons and other technical readers new to AI-assisted prototyping. Current policy, standard, and tool pages accessed **2026-11-08**. Examples use fabricated data and no patient records. FDA sources illustrate **United States** policy; IMDRF is international guidance, not a regulation adopted automatically in Thailand.

## 4. Calculation and research prototypes: clinical scores, PROM scoring, risk screening, CRFs, and research dashboards. [group b]

### Definitions, source selection, and mechanism

A clinical score or patient-reported outcome measure (PROM) is an **instrument with a specified construct, population, version, items, scoring rule, and interpretation**. An app that captures responses is a separate implementation. Validation of the original instrument does not validate a newly generated form or calculator. The AAOS lists different preferred PROMs by orthopedic subspecialty; for example, its current table lists KOOS, JR for total knee arthroplasty and PROMIS Physical Function CAT among foot-and-ankle measures. These are recommendations for choosing measures, not approval of any AI-built scoring app. [@aaos2026preferred]

Lyman et al.'s original KOOS, JR paper derived and validated a seven-item short form in the knee arthroplasty context. Its Methods report a retrospective cohort of **2,291 patients** with pre-operative and two-year post-operative PROMs, and the paper reports external validation using the FORCE-TJR registry. The finding is about the instrument and its study population; it does **not** establish that a new prototype implements the items or scoring correctly, or that a different patient population has identical measurement properties. The authors also discuss limitations of derivation at one tertiary center. [@lyman2016koosjr]

The authoritative scoring chain for a PROM prototype is: select the exact measure and version → confirm permission to administer it → collect the right responses → apply version-specific missing-data rules → transform raw response data with the official table or service → display the output with its proper label and uncertainty → decide whether and how a clinician may use it. HealthMeasures' 2023 Physical Function manual specifies different versions and scoring paths; its current licensing page says licensing depends on measure and administration platform. HealthMeasures' interpretation guide explains that T-scores depend on a reference population and score direction depends on the domain. The report should therefore avoid copying items into an app, claiming a blanket license, or treating a T-score as a treatment threshold by itself. [@healthmeasures2023pf] [@healthmeasures2026license] [@healthmeasures2026interpret]

The source plan also proposes clinical scores and risk-screening prototypes. Those require an identified instrument, derivation and validation studies, calculation specification, and intended-use statement before any formula is coded. Its “Sepsis Score” label is ambiguous: it does not name a specific instrument, version, or population. Leave the formula and thresholds out unless a clinician selects an authoritative one. An AI-generated risk model is a distinct research object; TRIPOD+AI is a reporting guideline for studies developing or evaluating prediction models, **not** proof that a model is clinically valid. [@collins2024tripod] [@fda2026cds]

### Worked, source-traceable scoring example

For the adult **PROMIS Physical Function 4a short form v2.0**, the HealthMeasures manual explicitly states that a raw score of **10** maps to a **T-score of 34.4** with **standard error 2.3** (page 13, referring to Appendix 1); it gives a corresponding 95% interval of **29.9–38.9**. This is a published manual example, not an observed patient result or an inference from a different instrument. A demonstration app may test whether its lookup of the *versioned table* returns those values for the known fixture. The app should refuse to score an incomplete short form under a table requiring all items and route missing responses to the prescribed scoring service or a “cannot score” state, rather than silently treating blanks as zero. The manual discusses missing data and score direction. [@healthmeasures2023pf]

A reproducible test record would state: source document/version/date; synthetic raw input; exact expected T-score and standard error from the manual; implementation output; pass/fail; and reviewer. No clinical cutoff or treatment recommendation follows from this example. It does not assess whether the instrument is appropriate for a particular orthopedic service; that requires measure selection and local clinical judgment. [@healthmeasures2023pf] [@aaos2026preferred]

### CRFs and dashboards

A case report form (CRF) is a structured data-collection interface for a specified study. CDISC's CDASH model addresses variable organization, naming and attributes to support data collection and traceability; CDISC ODM v2.0 is an exchange/archival model that includes clinical data and metadata, administrative, reference and audit information. The original REDCap paper describes a metadata-driven research data-capture architecture and workflow. Together they support a design in which each field has a definition, unit, allowed values, source, visit, missingness code, and audit provenance, rather than a form generated solely from a narrative prompt. They do not imply that every local study must use CDISC or REDCap. [@cdisc2026cdash] [@cdisc2026odm] [@harris2009redcap]

For a synthetic knee arthroplasty CRF, the proposed field dictionary might contain `visit_date` (ISO date), `side` (left/right), `measure_version` (string), `raw_score` (integer or missing), and `score_status` (calculated/not calculable). These field names are **illustrative**, not CDISC variables or a clinical dataset. A dashboard should aggregate only defined eligible records, show denominator and missingness, and link each derived number back to data and transformation version. That is a design inference from CDISC traceability and ODM audit metadata, not a demonstrated dashboard outcome. [@cdisc2026cdash] [@cdisc2026odm]

### Why this matters; trade-offs and misconceptions

The 2024 MedCalc-Bench study assembled **1,047** manually reviewed cases over **55** medical calculation tasks and found failure modes in rule recall, variable extraction and arithmetic; it reported **50.9%** best baseline accuracy for GPT-4 with one-shot chain-of-thought under that study's Table 2 setup. That is *not* the error rate of current AI coding tools or orthopedic PROM apps. It does show why a clinician should supply a versioned rule and independent expected outcomes instead of asking a model to invent both formula and test. [@khandekar2024medcalc]

- Misconception: “The paper validated the score, so the generated app is validated.” The implementation can mis-handle version, reverse-score an item, omit missing-data logic, or report a wrong unit; software verification and clinical validation remain separate. [@lyman2016koosjr] [@healthmeasures2023pf] [@imdrf2017clinical]
- Misconception: “A dashboard percentage is self-explanatory.” Its eligibility rule, denominator, missingness, visit window, and measure version determine what it means. [@cdisc2026cdash] [@cdisc2026odm]
- Misconception: “A risk score is just arithmetic.” Selection of a predictor model and its intended population requires evidence beyond code execution and clear reporting. [@collins2024tripod] [@imdrf2017clinical]

```keytakeaways
- Choose the exact instrument and version before coding.
- Test a score against the authoritative scoring table.
- Missing answers require an explicit scoring rule.
- Instrument validity does not validate a new app.
- CRF fields need provenance, units, and missingness codes.
```

**Suggested visuals:** (1) source-to-output traceability table: measure/version → response rule → transformation → output → test, using the HealthMeasures manual's 10 → 34.4 and 2.3 example, explicitly labeled “manual fixture, no patient.” (2) CRF-to-dashboard lineage diagram showing variable dictionary, source record, transformation, denominator and displayed value; conceptual adaptation from CDISC CDASH/ODM, no fabricated performance data. (3) comparison table of fixed score, research risk model and dashboard, showing distinct evidence requirements.

## 5. Prototype verification: formulas, logic, edge cases, security, usability, clinical validity, and error handling. [group b]

### Layers of evidence

**Verification** asks whether software meets its specified requirements; **validation** asks whether the built system fulfills intended use and user needs. The FDA's 2023 device-software guidance documents this distinction for US device software and recommends risk-sensitive documentation. IMDRF's 2017 SaMD framework further separates (1) valid clinical association, (2) analytical/technical validation and (3) clinical validation for intended use in the target population. IMDRF explicitly states its principles are **not regulations** and must be adopted in jurisdiction-specific frameworks. [@fda2023software] [@imdrf2017clinical]

A prototype can pass one layer and fail another. A PROM lookup may match the official table but use a measure outside its intended population. A date scheduler may calculate correctly but present ambiguous reminders. A risk screen may discriminate in a retrospective dataset but lack evidence of clinical benefit in a live workflow. These are conceptual failure cases derived from the evidence-layer distinctions, not observed results of a particular prototype. [@imdrf2017clinical] [@fda2026humanfactors] [@collins2024tripod]

### Test design and mechanisms

For **formula/logic**, derive expected values from the source specification and prepare normal, boundary, impossible, missing and mixed-unit cases. Record exact source table, formula revision and implementation commit. The PROMIS manual's raw 10 → T 34.4 example is one fixed fixture; it cannot cover all boundaries. The MedCalc-Bench error analysis supports explicitly testing rule selection, attribute extraction and arithmetic as distinct stages. [@healthmeasures2023pf] [@khandekar2024medcalc]

For **error handling**, test malformed dates, duplicate appointments, unavailable external services, contradictory responses and incomplete forms. The minimum safe prototype behavior is a conspicuous “cannot compute/needs review” state that does not silently invent or coerce a value. This is a proposed acceptance criterion, not a named requirement in a clinical regulation. [@fda2023software] [@imdrf2017clinical]

For **security**, map data flows and permissions, then check input handling, access control, logging, dependencies and recovery. NIST SP 800-218's Secure Software Development Framework is a general set of recommended practices that can be integrated into development. FDA's current **February 2026** cybersecurity guidance addresses design, labeling and premarket documentation for US medical devices with cybersecurity risk; it superseded the 2025 guidance. Applying either to a prototype is a proportional engineering choice, not proof of compliance. [@nist2022ssdf] [@fda2026cyber]

For **usability**, observe representative intended users performing representative tasks and misusing the interface, then record task failures and understandability of warnings. FDA's August 2026 human-factors guidance focuses on intended users, uses and environments and on reducing use-related harm; its May 2026 companion guidance provides a risk-based framework for human-factors information in US device marketing submissions. W3C WCAG 2.2 offers testable web-accessibility criteria, but conformance to web standards alone is not clinical usability validation. [@fda2026humanfactors] [@fda2026hfinformation] [@w3c2024wcag]

For **clinical validity**, IMDRF's valid association/analytical/clinical framework is the organizing lens. If a risk prediction model is created, TRIPOD+AI describes transparent reporting of development and evaluation; its checklist does not itself prescribe or certify a successful study. A live-use evaluation additionally asks whether clinicians understand and use the output as intended, whether harms occur, and whether workflow improves in the target setting. No such evaluation exists for the synthetic examples here. [@imdrf2017clinical] [@collins2024tripod]

### Worked verification matrix

The table is a **proposed test plan** for the synthetic PROM lookup, not completed testing.

| Layer | Test fixture or observation | Expected evidence |
| --- | --- | --- |
| Source/version | Adult PROMIS Physical Function 4a v2.0 selected | Version and manual page recorded. [@healthmeasures2023pf] |
| Formula/lookup | Official manual raw-score fixture 10 | T-score 34.4 and SE 2.3, per page 13. [@healthmeasures2023pf] |
| Missing data | One response absent | Do not use complete-case lookup table; follow official scoring path or do not score. [@healthmeasures2023pf] |
| Interface | User sees score, version and uncertainty | Observe representative users; record misinterpretations. [@fda2026humanfactors] |
| Security | Anonymous test account attempts unauthorized access | Denial and audit event; no claim of full security from one test. [@nist2022ssdf] |
| Clinical validity | Intended population and action examined | Evidence of association, technical performance and clinical use separately. [@imdrf2017clinical] |

### Evidence and limits

The original KOOS, JR paper is an example of *instrument* derivation and validation, not software validation. IMDRF and FDA documents provide evaluation frameworks; they do not certify a prototype. TRIPOD+AI is a reporting standard; a complete checklist can make a study easier to judge but cannot transform weak data into strong evidence. W3C accessibility criteria likewise cover web accessibility, not diagnostic accuracy. These distinctions should be explicit in the report. [@lyman2016koosjr] [@imdrf2017clinical] [@collins2024tripod] [@w3c2024wcag]

```keytakeaways
- Test formulas against independent, versioned source values.
- A correct calculation can still serve the wrong clinical use.
- Test missing inputs, errors, access, and recovery.
- Observe intended users; record use errors.
- Clinical validity needs target-population evidence.
```

**Suggested visuals:** (1) nested evidence ladder: source rule → verification → usability → clinical association → analytical validation → clinical validation, adapted conceptually from FDA and IMDRF. (2) failure-mode/test matrix with the synthetic PROM fixture and no fabricated rates. (3) boundary diagram showing security and accessibility as cross-cutting rather than replacements for clinical evaluation.

## 6. Handoff from prototype to a clinical product with IT and software engineering review. [group b]

### Definition and mechanism

The handoff is a **decision package**, not a claim that a prototype is ready for patients. It should describe intended use, users, clinical setting, input/output definitions, source rules and licenses, code/dependency versions, architecture/data flows, test results, known failures, risk register, user-study findings, maintenance plan and unresolved decisions. The package gives engineering, IT/security, clinical leaders, and research/governance reviewers concrete material to examine. NIST SSDF provides general software-development practices; IMDRF's 2015 SaMD quality-management document maps software engineering activities to medical-device QMS concepts, and its 2017 document requires clinical-evaluation evidence if the product is SaMD. These are frameworks, not automatic approvals. [@nist2022ssdf] [@imdrf2015qms] [@imdrf2017clinical]

For **clinical content ownership**, the orthopedic team identifies the question, approved source, population and action limits; IT and engineers specify hosting, access, integration, versioning, tests, incident response and support; governance/research teams assess data permission, study design and oversight. This division is a proposed workflow synthesized from the source plan and the cited frameworks. It should be revised to match an actual institution, which has not been named. [@imdrf2015qms] [@who2021ethics] [@fda2023software]

For **regulatory triage**, describe the full intended software function before asking whether it is a regulated device or clinical decision support. The US FDA's January 2026 CDS guidance gives examples and statutory non-device criteria, while its 2023 device-software guidance describes documentation for software functions that are devices. The FDA's 2025 AI lifecycle document is still **draft and not for implementation** as of the 2026-11-08 fetch; it must not be presented as a binding or final requirement. The FDA's August 2025 predetermined change control plan (PCCP) guidance is final for AI-enabled devices and concerns planned, validated modifications in a marketing submission; it is not a generic requirement for every prototype. No Thai classification follows from any of these US documents. [@fda2026cds] [@fda2023software] [@fda2025aidraft] [@fda2025pccp]

For **data and security handoff**, list every data source, whether identifiable data are involved, access roles, external services, retention/deletion needs, logging and incident owners. FDA's current 2026 cybersecurity guidance addresses device software with cyber risk, and WHO's 2021 AI-for-health guidance frames accountability and human-rights considerations across health AI. A synthetic demo can document anticipated flows, but actual patient data cannot be assumed authorized by this report. [@fda2026cyber] [@who2021ethics]

For **usability and operational monitoring**, include observed task errors, communication of uncertainty, accessibility checks, failure recovery, change control, and plans to detect drift in live use if eventually deployed. FDA's human-factors and human-factors-information guidances are US-device examples. NIST AI RMF 1.0 is voluntary and use-case agnostic; it supports explicit risk governance, mapping, measurement and management but does not itself certify clinical performance. W3C WCAG 2.2 can guide accessible web-interface acceptance tests. [@fda2026humanfactors] [@fda2026hfinformation] [@tabassi2023airmf] [@w3c2024wcag]

### Worked synthetic handoff package

Suppose the fabricated follow-up scheduler from topic 2 is considered for real workflow. The handoff should include: “draft dates only, no automatic patient message”; a date/holiday rule and test fixtures; a diagram of who can see or change appointments; code revision and dependencies; threat model; user-test observations; an explicit list of unresolved questions about hospital scheduling interfaces and data permissions; and a stop condition if date, timezone or patient identity is uncertain. That package is **illustrative**. It does not demonstrate that the tool is clinically safe or that any institution will approve it. Its structure is inferred from NIST, FDA and IMDRF guidance. [@nist2022ssdf] [@fda2023software] [@imdrf2015qms]

### Evidence and caveats

IMDRF's clinical-evaluation document says its converged principles are not regulations and calls for valid clinical association, analytical validation, and clinical validation. The source plan's phrase “Prototype ≠ Clinical Product” aligns with this distinction but cannot by itself determine the exact path for an actual tool. The US FDA guidance pages are current as fetched 2026-11-08, but any later regulatory change must be checked before publication or deployment. [@imdrf2017clinical] [@fda2026cds]

- Misconception: “Handing over source code is enough.” Without intended use, tests, dependencies, data flows, owner and risk log, reviewers cannot reproduce or evaluate the prototype. This is a process inference from NIST/IMDRF/FDA documentation. [@nist2022ssdf] [@imdrf2015qms] [@fda2023software]
- Misconception: “A vendor's ability to publish equals institutional permission.” Publishing is a technical operation; local governance and clinical review remain separate. [@who2021ethics] [@fda2026cds]
- Misconception: “A draft FDA document is a current legal requirement.” The 2025 AI lifecycle guidance is explicitly draft and not for implementation. [@fda2025aidraft]

```keytakeaways
- Handoff a decision package, not only code.
- State intended use, data flow, tests, and unresolved risks.
- Engineering and clinical teams own different evidence.
- US guidance does not determine Thai classification.
- Publication and patient use require separate review.
```

**Suggested visuals:** (1) handoff checklist table keyed to owner/evidence/open decision, adapted from NIST/IMDRF/FDA. (2) prototype → evaluation → governance decision → controlled product flow, with a branch to stop or revise. (3) jurisdiction/status table: IMDRF nonbinding principles, FDA final guidance, FDA draft guidance, local Thai/institutional decision still needed. Avoid color alone for status; W3C accessibility principles support redundant labels. [@w3c2024wcag]

## Open questions / UNVERIFIED claims

- The source plan's “Sepsis Score” does not name a specific score, source paper, version or target population. No formula or threshold should be included until the user or an orthopedic clinical lead selects one.
- No actual hospital, IT environment, ethics board, data-protection policy, or deployment jurisdiction was specified. The handoff path and Thai regulatory classification remain unresolved.
- No clinical-validity study of any particular AI-generated orthopedic calculator, PROM app, CRF, dashboard or scheduler was supplied or found for this report. The cited instrument-validation study cannot be repurposed as software validation.
- HealthMeasures licensing and product policies are time-sensitive. The current page was checked 2026-11-08, but permissions for a specific instrument, translation, administration mode or institution must be verified for the actual implementation.
- The DECIDE-AI early-stage evaluation paper was discoverable by search but its primary full text could not be opened in this research browser; it is not used as evidence in these notes.
