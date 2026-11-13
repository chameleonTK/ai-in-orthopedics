# Developing and Evaluating Clinical Orthopedic AI — Outline

Status: approved
Language: en | Audience: technical readers new to the field, especially orthopedic surgeons | Depth: comprehensive | Date: 2026-11-08

The seven section topics and their order follow the user-approved `06-develop/topics.md`. Although this is fewer than the research-report skill's usual 8–12 comprehensive topics, each section contains substantial subsections. Target 25–35 body pages, 35–55 references, and 10–14 figures or tables. All reports use the common `_shared/latex/rr.sty` PDF style.

## Research questions

1. Which orthopedic AI tasks have been studied, and which claims rest only on retrospective performance?
2. How should a clinically meaningful target, dataset, annotation protocol, and reference standard be chosen?
3. Which metrics and external tests reveal failures hidden by an overall accuracy figure?
4. Does AI improve clinician decisions or workflow in the intended setting, compared with unaided care?
5. What do multimodal and foundation-model examples actually support for orthopedics, and what must be validated locally?
6. At which decisions must orthopedic surgeons work with statisticians, engineers, patients, and governance teams?

## Topics

### 1. Orthopedic use cases: fracture detection, osteoarthritis grading, segmentation, landmarks, alignment, implant identification, and pre-operative planning. [group a]

- Define input, target, output, clinical decision, and reference standard for each use case; distinguish detection, grading, localization, measurement, and planning.
- Compare original fracture and osteoarthritis studies with attention to external cohorts and difficult cases, not a single headline score.
- Use implant identification and radiographic measurement as examples of constrained tasks with clear pre-operative workflows.
- Explain how segmentation and landmark errors can propagate into alignment estimates or planning decisions.
- Key sources: [Oude Nijhuis et al., externally validated distal radius fracture localization](https://pubmed.ncbi.nlm.nih.gov/39820574/); [Vaattovaara et al., external knee osteoarthritis grading](https://pubmed.ncbi.nlm.nih.gov/40046240/); [Borjali et al., radiographic implant identification](https://pubmed.ncbi.nlm.nih.gov/31997411/); [Automated Identification of Orthopedic Implants on Radiographs Using Deep Learning](https://pubmed.ncbi.nlm.nih.gov/34350407/).
- Expected visuals: task-to-clinical-decision matrix; table comparing original studies by target, reference standard, and test setting; error-propagation diagram from image to plan.

### 2. Motion and rehabilitation use cases: gait, posture, range of motion, video, wearables, and monitoring. [group a]

- Separate measurement of movement from clinical inference about recovery or treatment response.
- Compare camera, smartphone, inertial sensor, and motion-capture approaches, including acquisition conditions and missing data.
- Examine measurement validity, repeatability, and longitudinal responsiveness in orthopedic cohorts rather than healthy volunteers alone.
- Discuss how home monitoring may shift the sampled population and create false reassurance or unnecessary alerts.
- Key sources: [Willi et al., shoulder range-of-motion video analysis against optical motion capture](https://pubmed.ncbi.nlm.nih.gov/42465809/); [Ghaffari et al., wearable gait recovery after knee arthroplasty](https://pubmed.ncbi.nlm.nih.gov/40931323/); [AI-driven knee video goniometer validation](https://pubmed.ncbi.nlm.nih.gov/40768930/); [Validation of a wearable knee-monitoring system](https://pubmed.ncbi.nlm.nih.gov/31783551/).
- Expected visuals: modality and measurement comparison table; monitoring pipeline from sensor to clinician interpretation; validity-versus-clinical-benefit ladder.

### 3. Data and ground truth: clinical question, dataset origin, annotation protocols, reference standards, and sufficient sample coverage. [group b]

- Start with intended use and eligible patients, image views, sites, devices, time periods, and exclusions before selecting a model.
- Define annotation instructions, annotator expertise, blinded adjudication, inter-rater agreement, and reference-standard uncertainty.
- Explain patient-level partitioning and separation of training, tuning, and test sets; assess prevalence and rare failure modes.
- Address representation across fracture types, disease severity, age, sex, implants, care settings, and acquisition conditions.
- Key sources: [FDA/IMDRF Good Machine Learning Practice guiding principles](https://www.fda.gov/medical-devices/artificial-intelligence-enabled-medical-devices/good-machine-learning-practice-medical-device-development-guiding-principles); [Oude Nijhuis et al., multi-site fracture data and surgeon review](https://pubmed.ncbi.nlm.nih.gov/39820574/); [Vaattovaara et al., consensus knee OA grading](https://pubmed.ncbi.nlm.nih.gov/40046240/); [CLAIM update for medical imaging AI reporting](https://www.nature.com/articles/s42256-023-00717-2).
- Expected visuals: dataset provenance and partition diagram; annotation/adjudication workflow; coverage matrix by patient and imaging subgroup.

### 4. Evaluation beyond accuracy: sensitivity, specificity, predictive values, calibration, subgroup performance, failure cases, and dataset shift. [group b]

- Work a small synthetic confusion matrix by hand to explain sensitivity, specificity, and prevalence-dependent predictive values.
- Choose metrics that match detection, ordinal grading, localization, segmentation, measurement, and risk prediction; distinguish discrimination from calibration.
- Compare internal and external performance; assess confidence intervals, subgroup slices, reader disagreement, and clinically consequential errors.
- Examine shifts in patient mix, acquisition protocol, hardware, site, and time, with a monitoring plan after deployment.
- Key sources: [STARD-AI diagnostic accuracy reporting guideline](https://www.nature.com/articles/s41591-025-03953-8); [TRIPOD+AI prediction-model reporting guideline](https://www.bmj.com/content/385/bmj-2023-078378); [Vaattovaara et al., per-grade OA diagnostic metrics](https://pubmed.ncbi.nlm.nih.gov/40046240/); [FDA/IMDRF Good Machine Learning Practice guiding principles](https://www.fda.gov/medical-devices/artificial-intelligence-enabled-medical-devices/good-machine-learning-practice-medical-device-development-guiding-principles).
- Expected visuals: synthetic 2×2 table with derived metrics; metric-by-task table; subgroup and shift audit matrix.

### 5. Internal and external clinical validation: human-plus-AI performance and effects on actual workflow. [group c]

- Distinguish retrospective model testing, independent external validation, reader studies, prospective workflow pilots, and patient-outcome trials.
- Compare AI alone, clinician alone, and clinician with AI, including sensitivity, time, errors, trust, and downstream actions.
- Examine contrasting original reader studies, including ones that show workflow benefits without diagnostic-performance gains.
- Plan early-stage evaluation and reporting with human factors, failure capture, and prospective monitoring.
- Key sources: [Prospective fracture-detection workflow integration](https://pubmed.ncbi.nlm.nih.gov/36676172/); [Prospective crossover study of musculoskeletal radiograph AI tools](https://pubmed.ncbi.nlm.nih.gov/40975012/); [Deep learning assistance across clinician types](https://pubmed.ncbi.nlm.nih.gov/36083847/); [DECIDE-AI early-stage clinical evaluation guideline](https://pubmed.ncbi.nlm.nih.gov/35585198/).
- Expected visuals: evidence-stage ladder; human-plus-AI versus human-alone study table; workflow endpoints and error-capture diagram.

### 6. Multimodal models and data: imaging, notes, laboratory results, PROMs, gait, video, and wearables; verify the plan's MedGemma, MedSAM2/MedSAM3, and Medical ThaiLLM examples. [group c]

- Define multimodal input and information fusion, including modality-specific missingness, temporal alignment, and leakage risks.
- Use MedGemma's official model card to distinguish a developer foundation model from a validated orthopedic clinical product.
- Compare the research status and naming of MedSAM2, Medical SAM 2, and MedSAM3; treat arXiv manuscripts as research prototypes unless stronger evidence is found.
- Investigate the ambiguous “Medical ThaiLLM” label: distinguish the ThaiLLM initiative from published Thai medical language models such as Eir rather than assuming they are the same model.
- Key sources: [Google MedGemma model card](https://developers.google.com/health-ai-developer-foundations/medgemma/model-card); [MedSAM2 original paper](https://arxiv.org/abs/2504.03600); [MedSAM3 original preprint](https://arxiv.org/abs/2511.19046); [Eir: Thai Medical Large Language Models](https://arxiv.org/abs/2409.08523).
- Expected visuals: multimodal data-flow and leakage diagram; model/provenance/validated-use comparison table; source-to-label verification table for the Thai model names.

### 7. The orthopedic surgeon's role in selecting the problem, creating labels, assessing evidence, and deciding whether a model should be built or used. [group c]

- Frame the surgeon as the owner of the clinical problem and intended decision, working with radiology, rehabilitation, data science, engineering, and patients.
- Specify surgeon contributions to annotation instructions, adjudication, clinically meaningful failure definitions, and subgroup selection.
- Use the evidence-stage and deployment checks to decide whether an existing validated tool, a research model, or no AI is appropriate.
- Distinguish clinical leadership from software, regulatory, privacy, and institutional approval responsibilities.
- Key sources: [FDA/IMDRF Good Machine Learning Practice guiding principles](https://www.fda.gov/medical-devices/artificial-intelligence-enabled-medical-devices/good-machine-learning-practice-medical-device-development-guiding-principles); [Prospective fracture-detection workflow integration](https://pubmed.ncbi.nlm.nih.gov/36676172/); [DECIDE-AI guideline](https://pubmed.ncbi.nlm.nih.gov/35585198/); [Google MedGemma intended use and limitations](https://developers.google.com/health-ai-developer-foundations/medgemma/model-card).
- Expected visuals: surgeon-and-team responsibility map; build-versus-buy-versus-do-not-deploy decision tree.

## Research groups

- **a — topics 1–2:** imaging and motion/rehabilitation use cases.
- **b — topics 3–4:** data, reference standards, metrics, and dataset shift.
- **c — topics 5–7:** clinical validation, multimodal models, and surgeon decision-making.

## Out of scope

- No patient-specific diagnosis, treatment recommendation, or use of identifiable patient data in examples.
- No claim that a model card, preprint, retrospective test, or regulatory listing by itself proves patient benefit.
- The supplied source's chest-X-ray deployment story is outside orthopedics; include only as a clearly marked comparison if primary sources verify it and it adds value.
- Thai legal requirements and general AI governance are treated in the separate Responsible AI report; cross-reference where necessary.

## Source-thin areas and open decisions

- Direct clinical-outcome evidence for gait, posture, range-of-motion, and rehabilitation monitoring appears thinner than measurement-validity evidence. Preserve the distinction throughout.
- The exact product “Medical ThaiLLM” is not yet identifiable from a primary source. Research the ThaiLLM initiative and Eir separately; leave the original label unresolved if the source plan intended a different model.
- MedSAM2, Medical SAM 2, and MedSAM3 are distinct research names with uneven peer-review and orthopedic validation. Do not merge them or imply clinical readiness.
- No user decision is needed to proceed with the approved scope; uncertain product identity and unsupported clinical claims must remain labelled or omitted.
