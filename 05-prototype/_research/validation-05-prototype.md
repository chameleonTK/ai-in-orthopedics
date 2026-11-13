# Level 5 PROTOTYPE — independent validation

Validated 8 November 2026 against the report text, research notes, cited primary papers, official product documentation, and original guidance. The report is a design and evidence review. Its synthetic examples are not clinical test results.

## Claims checked

**48 claims checked**, spread across all eight report sections. The numbered findings below identify the claim and the opened source; all were confirmed within the stated source scope.

1. Claude Code runs in a terminal and can inspect files and run commands — [Anthropic](https://code.claude.com/docs/en/how-claude-code-works).
2. Its documented loop gathers context, takes action, and verifies results — [Anthropic](https://code.claude.com/docs/en/how-claude-code-works).
3. Google Colab is a hosted Jupyter notebook service — [Google](https://research.google.com/colaboratory/faq.html).
4. Colab runtime limits and lifetime vary — [Google](https://research.google.com/colaboratory/faq.html).
5. Mounted Drive can be read by notebook code — [Google](https://research.google.com/colaboratory/faq.html).
6. Google's March 2026 AI Studio announcement describes prompt-to-web-app construction — [Google](https://blog.google/innovation-and-ai/technology/developers-tools/full-stack-vibe-coding-google-ai-studio/).
7. That announcement describes Firebase integration with approval — [Google](https://blog.google/innovation-and-ai/technology/developers-tools/full-stack-vibe-coding-google-ai-studio/).
8. Google's May 2026 announcement describes preview editing — [Google](https://blog.google/innovation-and-ai/technology/developers-tools/google-ai-studio-io-2026/).
9. The May announcement describes native Android building — [Google](https://blog.google/innovation-and-ai/technology/developers-tools/google-ai-studio-io-2026/).
10. Lovable projects can sync code to GitHub, GitLab, or Bitbucket — [Lovable](https://docs.lovable.dev/introduction/welcome).
11. Lovable publishing produces a live URL with audience controls — [Lovable](https://docs.lovable.dev/features/publish).
12. Lovable's quick security scan is part of its publish dialog — [Lovable](https://docs.lovable.dev/features/publish).
13. Findings do not block Lovable publishing by default, though workspace policies can change this — [Lovable](https://docs.lovable.dev/features/publish).
14. Lovable's deep scan covers code patterns beyond the quick scan — [Lovable](https://docs.lovable.dev/features/security).
15. Anthropic distinguishes consumer and commercial Claude Code data-training policies — [Anthropic](https://code.claude.com/docs/en/data-usage).
16. Anthropic's commercial default excludes model training on prompts/code unless a customer opts in — [Anthropic](https://code.claude.com/docs/en/data-usage).
17. The WHO surgical checklist implementation manual is a 2009 publication — [WHO](https://www.who.int/publications/i/item/9789241598590).
18. WHO describes local adaptation and multidisciplinary involvement for checklist implementation — [WHO](https://www.who.int/publications/i/item/9789241598590).
19. AHRQ's linked implementation manual was created for primary care EHR clinical decision support — [AHRQ](https://www.ahrq.gov/evidencenow/tools/cds-implementation.html).
20. The AHRQ resource covers project definition, data, build, evaluation, and monitoring — [AHRQ](https://www.ahrq.gov/evidencenow/tools/cds-implementation.html).
21. FDA's current Clinical Decision Support Software guidance is final and dated January 2026 — [FDA](https://www.fda.gov/regulatory-information/search-fda-guidance-documents/clinical-decision-support-software).
22. That guidance addresses the statutory non-device CDS criteria, not an automatic classification for a hypothetical app — [FDA](https://www.fda.gov/regulatory-information/search-fda-guidance-documents/clinical-decision-support-software).
23. AAOS lists different preferred PROMs by orthopedic specialty — [AAOS](https://www.aaos.org/quality/research-resources/patient-reported-outcome-measures/performance-measures-by-orthopaedic-subspecialty/).
24. AAOS lists KOOS Jr. for total knee arthroplasty — [AAOS](https://www.aaos.org/quality/research-resources/patient-reported-outcome-measures/performance-measures-by-orthopaedic-subspecialty/).
25. AAOS lists PROMIS Physical Function CAT for foot and ankle — [AAOS](https://www.aaos.org/quality/research-resources/patient-reported-outcome-measures/performance-measures-by-orthopaedic-subspecialty/).
26. The cited PROMIS Physical Function 4a v2.0 fixture maps raw score 10 to T-score 34.4 — [HealthMeasures manual](https://www.healthmeasures.net/images/PROMIS/manuals/Scoring_Manual_Only/PROMIS_Physical_Function_User_Manual_and_Scoring_Instructions_02202023.pdf).
27. That fixture gives standard error 2.3 — [HealthMeasures manual](https://www.healthmeasures.net/images/PROMIS/manuals/Scoring_Manual_Only/PROMIS_Physical_Function_User_Manual_and_Scoring_Instructions_02202023.pdf).
28. The manual gives a 95% interval of 29.9–38.9 for that fixture — [HealthMeasures manual](https://www.healthmeasures.net/images/PROMIS/manuals/Scoring_Manual_Only/PROMIS_Physical_Function_User_Manual_and_Scoring_Instructions_02202023.pdf).
29. HealthMeasures' licensing pathway varies by measure and mode of administration — [HealthMeasures](https://healthmeasures.net/implement/steps-to-license/).
30. MedCalc-Bench evaluated 1,047 manually reviewed instances — [original paper](https://arxiv.org/html/2406.12036v4).
31. It covered 55 calculation tasks — [original paper](https://arxiv.org/html/2406.12036v4).
32. Its reported best baseline was GPT-4 one-shot chain-of-thought accuracy of 50.9% — [original paper](https://arxiv.org/html/2406.12036v4).
33. Its error analysis separated rule knowledge, entity extraction, and arithmetic — [original paper](https://arxiv.org/html/2406.12036v4).
34. The paper appeared in the NeurIPS 2024 Datasets and Benchmarks Track; the bibliography's title, author list, year, and venue match — [proceedings](https://proceedings.neurips.cc/paper_files/paper/2024/hash/99e81750f3fdfcaf9613db2dbf4bd623-Abstract-Datasets_and_Benchmarks_Track.html).
35. The KOOS, JR paper describes a seven-item knee arthroplasty outcome instrument — [original paper](https://link.springer.com/article/10.1007/s11999-016-4719-1).
36. Its original registry derivation involved 2,291 primary unilateral TKA patients — [original paper](https://link.springer.com/article/10.1007/s11999-016-4719-1).
37. The KOOS, JR bibliography's title, authors, year, venue, volume, and pages match — [publisher record](https://link.springer.com/article/10.1007/s11999-016-4719-1).
38. CDISC CDASH addresses collection variable organization, naming, and attributes — [CDISC](https://www.cdisc.org/standards/foundational/cdash/cdash-2-1).
39. CDISC ODM v2.0 includes clinical data, metadata, administrative data, and audit information — [CDISC](https://www.cdisc.org/standards/data-exchange/odm-xml/odm-v2-0).
40. The REDCap paper's title, six authors, 2009 journal venue, and DOI match the bibliography — [PubMed original record](https://pubmed.ncbi.nlm.nih.gov/?term=18929686).
41. TRIPOD+AI is a 2024 reporting guideline for regression and machine-learning prediction models — [original BMJ paper](https://www.bmj.com/content/385/bmj-2023-078378).
42. IMDRF separates valid clinical association, analytical/technical validation, and clinical validation — [IMDRF](https://www.imdrf.org/sites/default/files/docs/imdrf/final/technical/imdrf-tech-170921-samd-n41-clinical-evaluation_1.pdf).
43. IMDRF says its converged principles are not themselves regulations — [IMDRF](https://www.imdrf.org/sites/default/files/docs/imdrf/final/technical/imdrf-tech-170921-samd-n41-clinical-evaluation_1.pdf).
44. FDA's medical-device cybersecurity guidance is final, dated February 2026, and supersedes the June 2025 version — [FDA](https://www.fda.gov/regulatory-information/search-fda-guidance-documents/cybersecurity-medical-devices-quality-management-system-considerations-and-content-premarket).
45. FDA's human-factors device guidance is final and dated August 2026 — [FDA](https://www.fda.gov/regulatory-information/search-fda-guidance-documents/applying-human-factors-and-usability-engineering-medical-devices).
46. FDA's companion submission-information guidance is final and dated May 2026 — [FDA](https://www.fda.gov/regulatory-information/search-fda-guidance-documents/content-human-factors-information-medical-device-marketing-submissions).
47. FDA's AI device lifecycle guidance remains draft and explicitly not for implementation — [FDA](https://www.fda.gov/regulatory-information/search-fda-guidance-documents/artificial-intelligence-enabled-device-software-functions-lifecycle-management-and-marketing).
48. FDA's AI device predetermined change control plan guidance is final and dated August 2025 — [FDA](https://www.fda.gov/regulatory-information/search-fda-guidance-documents/marketing-submission-recommendations-predetermined-change-control-plan-artificial-intelligence).

## Fixes applied

No factual correction was needed. The report already restricts the MedCalc-Bench accuracy to its 2024 experimental setup, treats the FDA material as US guidance, and distinguishes synthetic fixtures from clinical outcomes. A later user-requested practical revision mapped all four named platforms to specific orthopedic prototypes and added an independently calculated synthetic follow-up-date fixture. Its product capabilities trace to the official sources checked in claims 1–16; the dates are a constructed example, not clinical evidence.

## Structure and visual check

The six approved subtopics appear in order after the introduction; the final section supplies the synthesis. Each section ends with the shared `keytakeaways` environment. Figures and tables are conceptual or trace to named sources. The abstract matches the report. No TODO or validation provenance appears in the PDF. Pages 7, 18, and 30 were rendered and inspected initially; revised pages 7–8 were rendered and reinspected after the practical addition. Table text, headers, margins, references, and links remain legible without clipping. `check_report.py` reports **PASS** after rebuild: 32 pages, 8 sections, 250 citations, 35 references, 6 figures, 9 tables, 8 takeaway boxes, and 0 unused references.

## Still UNVERIFIED

- The exact current AI Studio Build documentation and account-specific data-processing, hosting, and deployment terms could not be verified from the technical documentation endpoint. The report limits itself to Google-authored announcements and does not grant patient-data permission.
- No comparative orthopedic trial of Claude Code, Colab, AI Studio, and Lovable was identified; no tool ranking is asserted.
- No controlled clinical outcome evidence was found for the five hypothetical workflow prototypes or the synthetic calculation and research apps. The report does not claim effectiveness.
- The 2023 PROMIS manual fixture was confirmed, but the exact permissions and current scoring material for a future institutional implementation must be rechecked against the chosen measure and version. A newer HealthMeasures manual exists; its revisions were not reconciled here.
- The DECIDE-AI original full text was inaccessible in this pass and is not used as evidence.

## Issues needing user decision

- Select the exact clinical score intended by the plan's phrase “Sepsis Score,” including instrument, version, population, and clinical use, before any formula or threshold is added.
- For a real prototype, name the institution, approved workflow, data environment, intended users, and clinical owner. These determine access, privacy, regulatory, and evaluation decisions; the report cannot make them from the source plan.
