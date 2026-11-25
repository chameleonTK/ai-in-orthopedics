# RESEARCH extension — approved pages 37–45

Insertion after existing page 36, preserving all 78 existing slides. The revised deck has 87 pages.

## **Page 37**

- **Page title:** DESIGN AND ANALYSIS: The research question determines the study design and estimand
- **Objective of this page:** Explain how researchers translate a clinical question into an appropriate study design and clearly defined statistical objective.
- **Content Outline:**

  **Choose a study design that answers the research question**

  \| Study design | Research purpose | Reporting guideline |\
  \|---|---|---|\
  \| Randomized controlled trial | Estimate the effect of an assigned intervention | SPIRIT / CONSORT |\
  \| Observational study | Investigate relationships between exposures and outcomes | STROBE |\
  \| Diagnostic accuracy study | Evaluate the performance of a diagnostic test | STARD |\
  \| Systematic review | Synthesize evidence from existing studies | PRISMA |

  **Define the estimand — what exactly do we want to estimate?**
  - Target population.
  - Treatment conditions being compared.
  - Outcome and measurement time.
  - Handling of events such as treatment switching.
  - Population-level summary measure.

  **Example:** The effect of assignment to home rehabilitation versus the effect of actually completing home rehabilitation.

  These represent different scientific questions.

  **Key message:** A reporting checklist improves transparency but cannot compensate for an inappropriate study design.
- **Visual / Layout Suggestion:** Two-column layout. The left column contains the study-design comparison table. The right column contains a five-component estimand diagram. At the bottom, contrast assignment and adherence using two simple patient-flow diagrams.
- **Short script for presenter:** “Before asking AI to recommend a statistical model or generate analysis code, we must decide what scientific quantity we want to estimate. Even a technically correct analysis may answer the wrong research question if the estimand has not been properly specified.”
- **Source:** [Hernán and Robins (2016), Using Big Data to Emulate a Target Trial](https://pubmed.ncbi.nlm.nih.gov/26994063/?utm_source=chatgpt.com); [ICH E9(R1) — Estimands and Sensitivity Analysis](https://www.fda.gov/regulatory-information/search-fda-guidance-documents/e9r1-statistical-principles-clinical-trials-addendum-estimands-and-sensitivity-analysis-clinical?utm_source=chatgpt.com); [SPIRIT and CONSORT 2025](https://www.consort-spirit.org/published-statements?utm_source=chatgpt.com); [EQUATOR Network](https://www.equator-network.org/?utm_source=chatgpt.com).

## **Page 38**

- **Page title:** DESIGN AND ANALYSIS: Define data and analysis rules before collecting data
- **Objective of this page:** Introduce data dictionaries, data provenance, and independent validation of AI-generated analysis code.
- **Content Outline:**

  **Example data dictionary**

  \| Variable | Definition | Required specification |\
  \|---|---|---|\
  \| `rehab_group` | Rehabilitation strategy | Assigned treatment or actual attendance |\
  \| `baseline_function` | Preoperative function | Instrument and measurement window |\
  \| `function_12m` | Function at 12 months | Instrument, valid range, visit window |\
  \| `adherence` | Rehabilitation participation | Operational definition |\
  \| `missing_reason` | Reason for unavailable data | Prespecified categories |

  **Test AI-generated analysis using synthetic data**

  \| Assigned group | Assigned | Observed | Missing |\
  \|---|---:|---:|---:|\
  \| Home rehabilitation | 50 | 42 (84%) | 8 (16%) |\
  \| Outpatient rehabilitation | 50 | 40 (80%) | 10 (20%) |\
  \| Total | 100 | 82 (82%) | 18 (18%) |

  **Before accepting AI-generated code:**
  - Verify data transformations and denominator calculations.
  - Check that missing values remain identifiable.
  - Confirm that the code implements the prespecified analysis.
  - Obtain independent statistical review.

  **Key message:** Executable code is not necessarily scientifically valid code.
- **Visual / Layout Suggestion:** Two large cards labeled “Data definition” and “Analysis verification.” Below them, show a horizontal provenance chain:

  Approved raw data → Data dictionary → Transformation code → Analysis output → Manuscript table
- **Short script for presenter:** “AI can assist in generating a data dictionary or analysis code, but each variable and transformation must be defined independently. A small synthetic dataset with known expected results is a useful starting point for checking the implementation.”
- **Source:** [Hernán and Robins (2016)](https://doi.org/10.1093/aje/kwv254?utm_source=chatgpt.com); [Chan et al. (2025), SPIRIT 2025](https://doi.org/10.1136/bmj-2024-081477?utm_source=chatgpt.com); [Hopewell et al. (2025), CONSORT 2025](https://doi.org/10.1136/bmj-2024-081123?utm_source=chatgpt.com); [NIH Policy for Data Management and Sharing](https://www.grants.nih.gov/grants/guide/notice-files/NOT-OD-21-013.html?utm_source=chatgpt.com).

## **Page 39**

- **Page title:** DESIGN AND ANALYSIS: Use Obsidian and Gemini Notebook to maintain a research knowledge base
- **Objective of this page:** Demonstrate how interconnected research notes and AI-assisted document exploration can support methodological planning.
- **Content Outline:**

  **Tool 1 — Obsidian**

  Organize research knowledge into interconnected notes:

  \| Note category | Example content |\
  \|---|---|\
  \| Research question | PICOTS and question revisions |\
  \| Literature | Individual study summaries and source links |\
  \| Methodology | Study design and methodological decisions |\
  \| Data dictionary | Variable definitions |\
  \| Analysis plan | Proposed statistical methods |\
  \| Research decisions | Unresolved questions and justifications |

  **Example knowledge connections:**

  Research Question ↔ Literature Evidence ↔ Research Gap ↔ Study Protocol ↔ Analysis Plan

  **Tool 2 — Gemini Notebook**

  Import relevant methodological references and approved, non-sensitive protocol drafts to identify possible omissions.

  **Example prompt:**
  > Compare the proposed study protocol with the supplied methodological references and reporting guidelines. Identify missing definitions, inconsistent outcomes, potential sources of bias, and unresolved analysis decisions. Cite the supporting source and distinguish explicit requirements from your suggestions.
  **Important boundary:** Neither tool replaces an approved clinical data-management system, statistical software, or expert methodological review.
- **Visual / Layout Suggestion:** On the left, show an illustrative Obsidian knowledge graph centered on “TKA Rehabilitation Research.” On the right, show Gemini Notebook comparing the study protocol with methodological references. Place a small human-review gate at the bottom.
- **Short script for presenter:** “Research knowledge is often scattered across papers, notes, spreadsheets, and multiple versions of a protocol. Obsidian helps connect those records, while Gemini Notebook can assist in examining methodological documents. Their role is to support organization and discussion, not to determine the final methodology.”
- **Source:** [Obsidian — Backlinks](https://obsidian.md/help/plugins/backlinks?utm_source=chatgpt.com); [Google — Use Chat in Gemini Notebook](https://support.google.com/gemininotebook/answer/16179559?utm_source=chatgpt.com); [Chan et al. (2025), SPIRIT 2025](https://doi.org/10.1136/bmj-2024-081477?utm_source=chatgpt.com).

# **Stage 5 — MANUSCRIPT**

## **Page 40**

- **Page title:** MANUSCRIPT: Every scientific claim must be traceable to supporting evidence
- **Objective of this page:** Introduce manuscript auditing and demonstrate how to detect unsupported conclusions, exaggerated interpretations, and numerical inconsistencies.
- **Content Outline:**

  **Illustrative AI-generated manuscript statement**
  > Supervised rehabilitation significantly improves 12-month function for all patients.
  **Underlying synthetic analysis**
  - Mean difference: +4 points.
  - 95% confidence interval: −2 to +10.
  - Observed outcomes: 82 of 100 randomized participants.

  **Identify the problems**

  \| Claim | Problem |\
  \|---|---|\
  \| “Significantly improves” | Confidence interval includes zero |\
  \| “Improves function” | Clinical importance of four points is unspecified |\
  \| “For all patients” | Generalization exceeds the available evidence |\
  \| No mention of missing data | 18 participants have missing outcomes |

  **Revised interpretation**
  > The estimated difference was 4 points (95% CI −2 to +10), with considerable uncertainty. Missing outcomes and clinical importance require further assessment.
  **Manuscript audit:** Abstract ↔ Results ↔ Tables ↔ Figures ↔ Discussion ↔ Conclusions
- **Visual / Layout Suggestion:** Use a before-and-after composition. Place the original claim in a pale-red card and the corrected interpretation in a pale-green card. Between them, show a simple confidence-interval plot crossing the zero-effect line.
- **Short script for presenter:** “One of the greatest risks of AI-assisted academic writing is that an uncertain result becomes a confident statement. Every important manuscript claim must be reconciled with the original analysis, the study design, and the statistical uncertainty.”
- **Source:** [ICMJE — Preparing a Manuscript for Submission](https://www.icmje.org/recommendations/browse/manuscript-preparation/preparing-for-submission.html?utm_source=chatgpt.com); [Hopewell et al. (2025), CONSORT 2025](https://doi.org/10.1136/bmj-2024-081123?utm_source=chatgpt.com).

## **Page 41**

- **Page title:** MANUSCRIPT: A real citation does not necessarily support the scientific claim
- **Objective of this page:** Present academic evidence concerning fabricated and inaccurate AI-generated references, followed by a practical citation-verification workflow.
- **Content Outline:**

  **Study 1 — Bhattacharyya et al. (2023)**

  Evaluation of 115 references from 30 ChatGPT-generated medical papers.

  \| Reference category | Percentage |\
  \|---|---:|\
  \| Fabricated | 47% |\
  \| Real but inaccurate | 46% |\
  \| Real and accurate | 7% |

  **Study 2 — Walters and Wilder (2023)**

  Evaluation of 636 AI-generated citations across 84 literature reviews.

  \| Model | Fabricated citations |\
  \|---|---:|\
  \| GPT-3.5 | 55% |\
  \| GPT-4 | 18% |

  **Two levels of citation verification**

  \| Verification level | What must be checked |\
  \|---|---|\
  \| **Bibliographic verification** | Authors, title, journal, publication year, DOI or PMID |\
  \| **Evidence verification** | Whether the original study supports the precise scientific statement |

  **Practical workflow using PubMed and Gemini Notebook:**

  Verify the reference in PubMed → Open the original publication → Locate the supporting passage using Gemini Notebook → Confirm the claim manually

  *The reported percentages describe specific historical model evaluations, not the error rates of current AI systems.*
- **Visual / Layout Suggestion:** Two academic evidence cards on the left, using a stacked bar and a paired bar chart. On the right, show a two-stage verification process labeled “Does the paper exist?” and “Does it support the claim?”
- **Short script for presenter:** “AI-generated citations can fail in two ways. The reference may not exist, or it may exist but fail to support the associated statement. Verifying a DOI addresses only the first problem. Researchers must also read the original evidence.”
- **Source:** [Bhattacharyya et al. (2023), High Rates of Fabricated and Inaccurate References in ChatGPT-Generated Medical Content](https://pubmed.ncbi.nlm.nih.gov/37337480/?utm_source=chatgpt.com); [Walters and Wilder (2023), Fabrication and Errors in the Bibliographic Citations Generated by ChatGPT](https://doi.org/10.1038/s41598-023-41032-5?utm_source=chatgpt.com).

## **Page 42**

- **Page title:** MANUSCRIPT: Use Stanford Agentic Reviewer as a preliminary scientific reviewer
- **Objective of this page:** Demonstrate AI-assisted manuscript critique while distinguishing reviewer-style feedback from validated scientific peer review.
- **Content Outline:**

  **Tool:** [Stanford Agentic Reviewer](https://paperreview.ai/?utm_source=chatgpt.com)

  **Practical workflow:**

  Authorized manuscript PDF → Related-literature retrieval → AI-generated review → Author investigation → Manuscript revision

  **Potential review topics:**
  - Clarity of the research contribution.
  - Methodological completeness.
  - Unsupported interpretations.
  - Related literature and possible omissions.

  **Academic evidence — Liang et al. (2024)**

  Among 308 surveyed researchers, 57.4% rated GPT-4-generated scientific feedback as helpful or very helpful.

  **Stanford Agentic Reviewer — ICLR 2025 evaluation**

  \| Measure | AI | Human |\
  \|---|---:|---:|\
  \| Score correlation with another human reviewer | 0.42 | 0.41 |\
  \| Acceptance discrimination (AUC) | 0.75 | 0.84 |

  *The acceptance comparison is influenced by the role of human reviewer scores in the actual conference decisions.*

  **Important limitation:** These evaluations do not establish equivalent peer-review performance for orthopedic clinical research.

  **Author response:** Investigate each comment, link it to supporting data or literature, document the resolution, and retain author accountability.
- **Visual / Layout Suggestion:** Three-part composition. The left panel shows an example reviewer interface. The center panel presents the evaluation results. The right panel shows a reviewer-comment ledger with three possible resolutions: Accept, Investigate, or Reject with justification.
- **Short script for presenter:** “An AI reviewer can be useful as an additional reader before manuscript submission. It may raise issues that authors have overlooked, but its comments remain suggestions. A convincing reviewer-style response does not necessarily establish methodological expertise or clinical correctness.”
- **Source:** [Liang et al. (2024), Can Large Language Models Provide Useful Feedback on Research Papers?](https://doi.org/10.1056/AIoa2400196?utm_source=chatgpt.com); [Stanford Agentic Reviewer — Technical Overview](https://paperreview.ai/tech-overview?utm_source=chatgpt.com); [ICMJE — Use of AI by Reviewers](https://www.icmje.org/recommendations/browse/artificial-intelligence/ai-use-by-reviewers.html?utm_source=chatgpt.com).

# **Stage 6 — SUBMISSION**

## **Page 43**

- **Page title:** SUBMISSION: Use Elsevier Journal Finder to identify candidate journals
- **Objective of this page:** Demonstrate AI-assisted journal selection and explain how to evaluate whether a journal is appropriate for a manuscript.
- **Content Outline:**

  **Tool:** [Elsevier Journal Finder](https://journalfinder.elsevier.com/?utm_source=chatgpt.com)

  **Practical workflow:**

  Manuscript title and abstract → Journal Finder → Candidate journals → Independent verification → Final journal selection

  **Example manuscript title:**

  *Home-Based versus Supervised Outpatient Rehabilitation Following Total Knee Arthroplasty: A Comparative Study of Functional Outcomes*

  **Journal evaluation checklist**

  \| Evaluation criterion | Where to verify |\
  \|---|---|\
  \| Aims and scope | Official journal website |\
  \| Article type | Guide for Authors |\
  \| Research audience | Recently published articles |\
  \| Indexing | Authoritative indexing database |\
  \| Publication charges | Official journal fee information |\
  \| Reporting requirements | Guide for Authors |\
  \| AI-use policy | Current journal and publisher instructions |

  **Important distinction:** PubMed, PubMed Central, and MEDLINE are not interchangeable. Confirm MEDLINE indexing through the journal's current NLM Catalog record.

  **Key message:** Journal matching is not an acceptance prediction.
- **Visual / Layout Suggestion:** Place a manuscript title and abstract card on the left, connected to a representative Journal Finder interface in the center. On the right, show three generic candidate-journal cards with verification checklists. Do not invent journal rankings, fees, or acceptance probabilities.
- **Short script for presenter:** “Journal Finder can help researchers identify journals whose scope may match a manuscript. However, the recommendations are only candidates. Researchers must independently verify journal suitability, indexing, publication charges, and author requirements.”
- **Source:** [Elsevier — Journal Selection](https://www.elsevier.com/publishing/publish-in-a-journal/journal-selection?utm_source=chatgpt.com); [Elsevier Journal Finder](https://journalfinder.elsevier.com/?utm_source=chatgpt.com); [National Library of Medicine — MEDLINE Frequently Asked Questions](https://www.nlm.nih.gov/medline/medline_faq.html?utm_source=chatgpt.com); [NLM Catalog](https://www.ncbi.nlm.nih.gov/nlmcatalog/?utm_source=chatgpt.com).

## **Page 44**

- **Page title:** SUBMISSION: Disclose AI assistance according to the target journal's requirements
- **Objective of this page:** Explain responsible AI disclosure, authorship accountability, and the importance of checking current publication policies.
- **Content Outline:**

  **Different types of AI assistance require different documentation**

  \| AI application | Information to document | Potential disclosure location |\
  \|---|---|---|\
  \| Language editing | Tool, purpose, author review | Declaration or acknowledgment |\
  \| Literature assistance | Tool, search role, source verification | Methods or declaration |\
  \| Data extraction | Model, procedure, validation | Methods |\
  \| Statistical analysis and coding | Model, code, tests, reproducibility | Methods |\
  \| Manuscript critique | Tool, purpose, author revisions | Declaration where required |

  **Publication guidance**

  \| Organization | Principal position |\
  \|---|---|\
  \| ICMJE | AI cannot qualify as an author; human authors remain accountable |\
  \| Elsevier | Distinguishes research-related AI from manuscript-preparation AI |\
  \| Orthopedic journal editors (2023) | AI use in research and reporting should be transparently documented |

  **Illustrative AI-use declaration — manuscript language editing**
  > During manuscript preparation, the authors used [tool and version] to assist with language revision and organization. All generated content was reviewed and revised by the authors, who take full responsibility for the accuracy, originality, and integrity of the final manuscript.
  **Before submission:** Verify the current target-journal policy, disclosure placement, confidentiality requirements, and any restrictions on AI-generated figures.
- **Visual / Layout Suggestion:** Two-column layout. The left column presents AI applications and corresponding documentation. The right column presents an example declaration in a manuscript-style card. Place the statement “AI ≠ Author” prominently underneath.
- **Short script for presenter:** “The relevant question is not simply whether AI was used, but what it was used for and how its contribution was verified. Language editing, data extraction, and statistical analysis have different methodological implications. Authors must follow the current policy of their target journal.”
- **Source:** [ICMJE — Use of AI by Authors](https://www.icmje.org/recommendations/browse/artificial-intelligence/ai-use-by-authors.html?utm_source=chatgpt.com); [Elsevier — Generative AI Policies for Journals](https://www.elsevier.com/about/policies-and-standards/generative-ai-policies-for-journals?utm_source=chatgpt.com); [Leopold et al. (2023), Artificial Intelligence Applications and Scholarly Publication in Orthopaedic Surgery](https://doi.org/10.2106/JBJS.23.00293?utm_source=chatgpt.com).

# **RESEARCH — Summary**

## **Page 45**

- **Page title:** AI-assisted research should produce a verifiable research record
- **Objective of this page:** Consolidate the six research stages into a practical research workflow and reinforce the relationship between AI assistance, scientific evidence, and human responsibility.
- **Content Outline:**

  \| Research stage | AI and digital tools | Artifact to retain | Human responsibility |\
  \|---|---|---|---|\
  \| **01 QUESTION** | STORM | PICOTS and question decision record | Clinical relevance and feasibility |\
  \| **02 SEARCH** | PubMed, Consensus, ResearchRabbit, Connected Papers | Search strategy and screening log | Retrieval and eligibility |\
  \| **03 STUDY-LEVEL EVIDENCE** | Gemini Notebook, Obsidian | Verified literature matrix and gap statement | Extraction accuracy and evidence appraisal |\
  \| **04 DESIGN AND ANALYSIS** | Obsidian, Gemini Notebook | Protocol, data dictionary, and analysis plan | Scientific and statistical validity |\
  \| **05 MANUSCRIPT** | Stanford Agentic Reviewer, Gemini Notebook | Claim ledger and revision record | Accuracy and interpretation |\
  \| **06 SUBMISSION** | Elsevier Journal Finder | Journal checklist and AI-use disclosure | Publication compliance |

  **Three principles of AI-assisted research:**
  - **Traceability:** Every consequential claim can be traced to its original evidence.
  - **Verification:** Every consequential AI output is independently checked.
  - **Accountability:** Every scientific decision has a responsible human owner.

  **Final takeaway:**

  AI can accelerate research activities, but scientific validity still depends on research methodology, evidence quality, and human judgment.
- **Visual / Layout Suggestion:** Reuse the six-stage horizontal pipeline introduced on Page 21, creating visual continuity between the opening and closing slides. Replace the main tool logos with the corresponding research artifacts. Below the pipeline, present three large icons representing traceability, verification, and accountability.
- **Short script for presenter:** “The objective of becoming an AI-powered orthopedic researcher is not simply to generate more research papers. It is to develop a research process in which evidence is accessible, decisions are documented, and scientific conclusions can be independently examined. AI assists the process; researchers remain responsible for its integrity.”
- **Source:** [Cochrane Handbook for Systematic Reviews of Interventions](https://training.cochrane.org/handbook?utm_source=chatgpt.com); [PRISMA 2020](https://doi.org/10.1136/bmj.n71?utm_source=chatgpt.com); [ICMJE Recommendations](https://www.icmje.org/recommendations/?utm_source=chatgpt.com).

