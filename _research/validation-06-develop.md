# Independent validation — Level 6 DEVELOP

Date: 8 November 2026. Report: `06-develop/report/main.tex` and its three included parts.

## Claims checked

I checked **57 distinct high-risk factual elements** across all seven approved topics against opened original studies, model cards, and the IMDRF primary guidance. Repeated statements of the same finding were counted once. The checks covered denominators, study settings, reported performance, reference standards, model identities, current guidance status, and what each study did not measure.

| Opened primary source | Elements | Finding |
| --- | ---: | --- |
| [Oude Nijhuis et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC11742337/) | 6 | Confirmed 659 training radiographs, 188 external patients, external AUC 0.88, sensitivity 82%, specificity 89%, and fracture polygon AP50 about 25. The source itself conflicts on external accuracy (82% abstract, 84% Results); the report avoids that metric. |
| [Vaattovaara et al.](https://oulurepo.oulu.fi/bitstream/handle/10024/54464/nbnfioulu-202503111954.pdf?isAllowed=y&sequence=1) | 5 | Confirmed the 208-knee external set, 0.693 multiclass balanced accuracy, 0.902 dichotomized balanced accuracy, grade-1 sensitivity 0.372, and ordinal grading target. |
| [Patel et al.](https://pubmed.ncbi.nlm.nih.gov/34350407/) | 4 | Confirmed 427 knee and 922 hip radiographs, 12 implant models, 178/180 unseen-set correct classifications, and specialist median 137/180. The deliberately balanced test cannot show broad catalog coverage. |
| [Rouzrokh et al.](https://pubmed.ncbi.nlm.nih.gov/35866648/) | 4 | Confirmed 846,988 DICOM files, 20,378 THA patients, 24.7% exclusions, and 99.9% *radiograph appearance* classification, which the report does not mislabel as operative-plan accuracy. |
| [Erne et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC9689840/) | 3 | Confirmed preoperative output rates 98.9% and 92.6% and weaker mLDFA ICC examples near 0.83–0.85; the report retains non-output as a limitation. |
| [Ghaffari et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC12604452/) | 3 | Confirmed 31 unilateral TKA patients, 16.2% average participant-week PROM missingness, and only 17 complete weekly PROM series. It is observational monitoring evidence. |
| [Mehta et al.](https://jamanetwork.com/journals/jamanetworkopen/fullarticle/2774354) | 3 | Confirmed discharge-home rates 56.8% versus 57.3%, rehospitalization 3.4% versus 12.2%, and that the bundled intervention was not an AI-model trial. |
| [Ruitenbeek et al.](https://pubs.rsna.org/doi/10.1148/radiol.243548) | 4 | Confirmed 1,500 patients at three hospitals, wrist/hand/finger sensitivity 75% versus 91%/94%, and pooled aided-reader sensitivity gain of 11 percentage points without a significant specificity change. |
| [Lenskjold et al.](https://www.nature.com/articles/s41598-024-75752-z) | 3 | Confirmed the 50-person external comparison, 8,273-person cohort, and 20–22% versus 13.6% laterality-flip disagreements. |
| [Yagis et al.](https://www.nature.com/articles/s41598-021-01681-w.pdf) | 2 | Confirmed 29–55 percentage-point slice-split inflation and approximately 96% versus 50% in the random-label illustration; the report correctly labels this non-orthopedic leakage evidence. |
| [Ben Arie et al.](https://pubmed.ncbi.nlm.nih.gov/42541590/) | 3 | Confirmed 989 patients, 4.5% positive predictive value, and 360 false positives versus eight false negatives. |
| [Belt et al.](https://pubmed.ncbi.nlm.nih.gov/39584823/) | 2 | Confirmed 40/44 THA prediction models could not be tested with the Dutch registry and poor calibration among the four tested. |
| [Oppenheimer et al.](https://www.mdpi.com/2075-1729/13/1/223/pdf?version=1673593199) | 5 | Confirmed 1,163 examinations/735 patients, Table 1's three sensitivity and specificity values, 35 changes, and 25 extra fracture detections. Found an internal inconsistency: the abstract says 33 changes correct, but detailed Results components total 31 correct and four incorrect. |
| [Badgeley et al.](https://arxiv.org/abs/1811.03695) | 3 | Confirmed 17,587 hip radiographs, AUC 0.78→0.86→0.91 with added variables, and AUC 0.52 after matching on patient and acquisition variables. |
| [MedGemma model card](https://developers.google.com/health-ai-developer-foundations/medgemma/model-card), [MedSAM2](https://arxiv.org/abs/2504.03600), [Medical SAM 2](https://arxiv.org/abs/2408.00874), [MedSAM3](https://arxiv.org/abs/2511.19046), [ThaiLLM model card](https://huggingface.co/ThaiLLM/ThaiLLM-30B-IQ), [ThaiLLM dataset card](https://huggingface.co/datasets/ThaiLLM/med-articles) | 5 | Confirmed MedGemma 1.5 is a 4B multimodal variant, MedSAM2 and Medical SAM 2 are distinct works, MedSAM3 remains a research preprint, and the owner-hosted ThaiLLM 30B page contains an 8B-labelled performance row. The report claims no orthopedic clinical efficacy for these models. |
| [IMDRF GMLP 2025](https://www.imdrf.org/sites/default/files/2025-02/IMDRF_AIML%20WG_GMLP_N88%20Final.pdf) | 2 | Confirmed the final 2025 principles and their development-guidance scope. They do not grant local approval or show effectiveness of a named product. |

Titles, author lists, years, and venues for the repeatedly cited works in this sample were compared with the opened original landing pages or PDFs. The synthetic prevalence matrix was separately recalculated: TP=90, FN=10, FP=90, TN=810 gives PPV 50% and NPV 98.78%; at 50% prevalence with 90% sensitivity/specificity both predictive values are 90%.

## Corrections applied

- In `_p3.tex` and `research-notes.md`, removed the unqualified “33 of 35 changes correct” statement. The published abstract says 33, but the detailed Results list 25 correct fracture inclusions, six correct exclusions, and four incorrect changes. The report now uses the unambiguous 35 changes and 25 additional fractures and explicitly flags the publication's inconsistent correct-change total.

## Structure and visual review

- `check_report.py` **PASS** after the correction and a later user-requested practical revision: 33 A4 pages, nine sections, 257 citation calls, 45 references, seven figures, eight tables, nine takeaway boxes; no unused reference or gate error. The revision adds a source-linked named-system-to-task table and a concrete BoneView reporting sequence using facts checked above.
- The seven source-plan topics appear in order, and each substantive section ends with a takeaway box. Product/status facts carry `\chk`; no `TODO`, `FIXME`, or unresolved citation was found in the report source.
- Visually inspected rendered pages 7, 20 after the correction, and 31; revised pages 5–6 were inspected after the practical addition. The clinical text, comparison tables, and bibliography are legible without clipping or overlap. The writer had already inspected all figure and table pages at handoff.

## Remaining UNVERIFIED

- “Medical ThaiLLM” in the supplied plan does not identify a unique model or version. The relationship among BDI's medical strand, the Med-ThaiLLM dataset project, and the `ThaiLLM-30B-IQ` card needs owner confirmation. The 8B-labelled performance row cannot support a 30B performance claim.
- The MedSAM3 preprint announces code and model release; current release status, orthopedic external validation, and clinical readiness were not established by the cited paper.
- SAMURAI-fracture is a trial **protocol**; recruitment/completion status and effect estimates were not verified from that source. No outcome effect is claimed.
- Home-video posture analysis, current approvals/availability for named research tools, and local clinical benefit of MedGemma, MedSAM, ThaiLLM, or Eir were not established by the opened sources. The report does not claim them.
- The plan supplies no specific hospital, patient population, intended decision, reference process, or Thai regulatory classification for an actual Level 6 deployment. Synthetic examples are labelled illustrative.

## Issues needing user decision

None to complete the research report. Before any project selection or clinical deployment, the user and local governance team must specify the intended orthopedic task and setting and confirm the exact Thai medical-model version if that example is to be used.
