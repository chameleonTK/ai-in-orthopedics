# Level 1 group a — research notes

Scope: English-language, comprehensive report for technical readers new to the field, especially orthopedic surgeons. This group covers approved outline topics 1–2. Studies and current documentation were accessed 2026-11-08. Model and product descriptions are time-sensitive as of that date. The source plan's journal-club, conference, and checklist examples are proposed uses unless a cited original study evaluated that use. All worked examples below are synthetic.

## Practical orthopedic uses: unfamiliar concepts, guidelines, treatment comparisons, journal clubs, case conferences, checklists, teaching, and patient explanations.

### Definition and mechanism

A conversational large language model accepts a text request, generates a response, and may revise it after feedback. In this report, **assistive use** means that a surgeon supplies a bounded, non-identifiable task and reviews the output before it is taught, published, sent, or used to inform care. It is useful to distinguish the task's output (draft explanation, letter, question list, comparison table) from any assertion that the model has established clinical truth. The published orthopedic studies below measure output quality or test performance, usually in simulated scenarios; they do not validate a general-purpose chatbot for autonomous patient care [@caterson2024application; @travis2025patient; @dagher2024guidelines].

A practical workflow has five reproducible steps: (1) define the audience and intended artifact; (2) supply permitted, non-identifiable source material; (3) request explicit structure and uncertainty; (4) compare the draft with the source or expert standard; and (5) make the surgeon's own final edit and decision. The first and last steps are human activities. This is a proposed workflow assembled from the plan and the need for clinician review shown by errors and omissions in the studies; it is not itself a measured intervention [@caterson2024application; @nassar2026blinded; @aaos2021knee].

### Practical task map and trade-offs

| Task in source plan | Plausible output | Evidence status by 2026-11-08 | Surgeon review point |
| --- | --- | --- | --- |
| Explain unfamiliar concept | Plain-language explanation and questions to ask | General educational use; orthopedic test and student-learning studies provide indirect evidence only [@gan2024integrating] | Check definitions against a textbook, guideline, or original study. |
| Summarize guideline | Population, recommendation, strength, exclusions | Guideline-concordance studies show both agreement and discordance [@wang2024prompt; @dagher2024guidelines] | Open the issuing body's original guideline and compare scope, date, and strength [@aaos2021knee]. |
| Compare treatment options | Option-by-option table with evidence and uncertainty | Treatment-question evaluations and vignette studies, not prospective care outcomes [@arora2024blinded; @dagher2024guidelines] | Check contraindications, disease severity, patient factors, and source citations. |
| Journal club or case conference | Agenda, appraisal questions, case summary | Proposed workflow from the supplied plan; no original outcome evaluation established here | Check the paper, data, and case facts; chair the discussion. |
| Checklist | Draft item list | Proposed workflow from the supplied plan | Verify every item against local policy and applicable guideline. |
| Resident teaching | Draft quiz, explanation, or simulated case | Orthopedic undergraduate trial measured test outcomes [@gan2024integrating] | Faculty checks answer and rationale; Level 1 topic 4 addresses independent reasoning. |
| Abstract or manuscript language | Edited prose | Proposed workflow here; dedicated research discussion is in Level 3 | Preserve methods, results, effect sizes, and authorship boundaries. |
| Patient explanation | Simplified draft or FAQ | Original orthopedic studies measured accuracy, readability, and fidelity [@travis2025patient; @nassar2026blinded; @kasapovic2024quality] | Check risks, alternatives, reading level, and completeness before use. |

The benefit is faster generation of candidate text or questions. The trade-off is that fluency can obscure omission, invented details, a mismatched reading level, or misplaced confidence. Across studies, the measured endpoint matters: a readable paragraph, high test score, reviewer preference, and patient comprehension are different outcomes [@caterson2024application; @gan2024integrating; @nassar2026blinded].

### Evidence from original orthopedic studies

**Clinical letters and plans.** Caterson et al. generated four elective and eleven fracture scenarios, passed each to ChatGPT and GPT-3, retained the first response, and had three senior orthopedic clinicians rate accuracy. ChatGPT letters scored 8.7/10 versus GPT-3 letters 7.3/10 (P=0.024); management plans scored 7.9/10 versus 6.8/10 (P<0.001). Flesch–Kincaid grade levels were 8.77 and 8.47, respectively, with no statistically significant difference in Table 2. The paper's Results and Discussion describe omissions and inappropriate insertions; it did not compare drafts with real clinicians' letters or test patient outcomes. The result supports reviewable drafting on simulated notes, not unreviewed deployment [@caterson2024application].

**Guideline or clinician concordance.** Dagher et al. constructed 100 de-identified vignettes across ten common conditions, each with representative imaging. ChatGPT-4 treatment recommendations matched AAOS clinical practice guidelines in 90/100 cases but the treating attending's plan in 78/100. The abstract identifies failures involving injury severity, progression, patient factors, and surgical contraindications. This is a comparison against specified references, not a patient-outcome trial; the 90% is conditional on those vignette and guideline choices [@dagher2024guidelines]. Wang et al. asked a narrower question—rating strength of 34 osteoarthritis recommendations under four prompts and nine model configurations, repeated five times. Their best model-prompt combination matched guideline strength 62.9% overall, and repeated-answer Fleiss κ varied from −0.002 to 0.984. The two percentages cannot be pooled or treated as conflicting estimates of one endpoint: the tasks, model configurations, prompts, and comparison measures differ [@wang2024prompt; @aaos2021knee].

**Therapeutic question answers.** Arora et al. used 25 orthopedic therapy questions from eight subspecialty areas, three chatbots, and six blinded expert reviewers (150 response evaluations). In Table 1, the evidence-indexed AskOE scored 372.6/500 overall, versus 227.7 for the tested ChatGPT configuration and 336.3 for Bing; all pairwise comparisons reported P<0.001. The ChatGPT configuration's referencing score was 3.1/100 versus 79.5/100 for AskOE. The study concerns the 2024 configurations, its own rubric, and expert preference; it does not show that any system's references are automatically correct or that outputs improve care [@arora2024blinded].

**Patient explanations.** Travis et al. assessed five standardized patient-oriented questions for each of six common procedures (30 generated answers) using ChatGPT-4o's web-enabled version in January 2025. Two resident surgeons rated responses, including an adapted DISCERN measure. The abstract reports mean DISCERN 43.5/80 (fair), over 90% factual accuracy by their rubric, and 36% of answers with misleading or incomplete information; risk explanations were weakest. These are output ratings on standardized questions, not a test of patient understanding or consent [@travis2025patient]. Kasapovic et al. evaluated generated information sheets for 20 orthopedic and trauma procedures with modified DISCERN and physician assessments; the abstract reports mean modified DISCERN 2.4/5 and 20% categorized as dangerous. The scales, prompts, model versions, and samples differ from Travis et al., so the estimates should not be combined as a single performance rate [@kasapovic2024quality].

**Simplifying existing patient material.** Nassar et al. used standardized prompts in March 2025 on 806 orthopedic patient education documents, with a blinded fidelity comparison on 86 documents for which human simplified versions existed. Mean English grade level fell from 8.6 to 6.1 with ChatGPT-4o; the PubMed abstract reports Spanish 5.8 to 3.5. Blinded clinicians found higher Spanish hallucinations than human simplifications for ChatGPT-4o, despite some favorable omission and inconsistency comparisons. A later ChatGPT-5 analysis was unblinded and post hoc. Readability improvement does not prove patient comprehension or safe use [@nassar2026blinded].

**Teaching.** Gan et al. first tested ChatGPT-4.0 on 1,051 orthopedic multiple-choice questions (742 correct, 70.60%; only 83/142 case-analysis questions correct, 58.5%). They then randomized 129 third-year undergraduates; 110 completed the trial (54 in the ChatGPT group, 56 controls). The Results section reports a difference in the orthopedic examination with P=.04, but the article's abstract and Results section disagree on the intervention mean, and the body gives a difference inconsistent with its displayed group means. The safest report presentation is the sample, endpoint, P value, and source inconsistency, without reproducing an unverified mean. The trial measured educational tests, not resident clinical reasoning or patient care [@gan2024integrating].

### Synthetic worked example and common misconceptions

**Illustrative case, not clinical advice:** A fictional adult with knee osteoarthritis asks for a simple description of treatment categories. The surgeon can supply the relevant approved guideline excerpt (for the correct population) and request a three-column draft: option, intended purpose, and important uncertainty. The surgeon then checks the draft line by line against the original AAOS guideline and removes anything outside its scope; the AAOS knee guideline explicitly excludes rheumatoid and other inflammatory arthropathies and does not cover knee arthroplasty recommendations [@aaos2021knee]. The same synthetic source could support a journal-club appraisal prompt and a resident quiz, but efficacy of these specific workflows has not been established.

Misconceptions to counter: (1) a polished explanation is necessarily accurate; Caterson et al. recorded inappropriate insertions [@caterson2024application]; (2) a high multiple-choice score means reliable case reasoning; Gan et al. found a lower score on case-analysis items [@gan2024integrating]; (3) readable text is complete or understood by patients; Nassar et al. measured text fidelity and readability, not actual patient comprehension [@nassar2026blinded]; (4) agreement with a guideline on selected vignettes is equivalent to autonomous clinical safety; Dagher et al. had residual discordant cases involving clinically important factors [@dagher2024guidelines].

### Suggested visuals

1. **Task–output–review matrix** using the table above, with evidence status and clinician check as columns. No invented efficacy scores.
2. **Study-design and outcome table** with Caterson (15 simulated scenarios, ratings), Dagher (100 de-identified vignettes, concordance), Gan (1,051 MCQs and 110 completers, test outcomes), and Nassar (806 texts/86 fidelity comparisons, readability and errors). Each number is from the cited original source [@caterson2024application; @dagher2024guidelines; @gan2024integrating; @nassar2026blinded].
3. **Synthetic patient-explanation loop** with source excerpt → AI draft → claim/risk audit → surgeon finalization. Label as conceptual workflow rather than tested intervention [@aaos2021knee; @travis2025patient].

```keytakeaways
- Choose a bounded task and a reviewable artifact.
- Simulated output ratings are not patient outcomes.
- Readability, completeness, and accuracy need separate checks.
- Guideline concordance depends on task and model configuration.
- A surgeon verifies every consequential statement before use.
```

## Prompt design for clinical and academic questions: task, context, constraints, output format, and uncertainty.

### Definition and mechanism

OpenAI's current documentation defines prompt engineering as writing instructions that help a model produce content meeting requirements, while noting nondeterminism and model-specific behavior. Anthropic's current documentation likewise recommends explicit desired format, context, and examples; Google's official Gemini guide describes prompt design as iterative and recommends clear instructions and few-shot examples. These are vendor instructions for their own systems, not clinical trial evidence; all are time-sensitive as accessed 2026-11-08 [@openai2026prompt; @anthropic2026prompt; @google2026prompt].

The proposed **six-field prompt** is an instructional design for the report, not a validated clinical prompt: (1) task and audience; (2) allowed source and background context; (3) constraints, including what must remain unchanged; (4) output schema; (5) uncertainty and missing-evidence labels; (6) human review question. The fields make the output easier to inspect. A prompt can steer the form of an answer, but cannot itself establish that the model's evidence is correct or that its clinical reasoning is valid [@wang2024prompt; @openai2026prompt; @dagher2024guidelines].

To repeat this by hand, start with a small source paragraph and ask for a two-column extraction of claim and supporting sentence; compare each cell with the source. Then add an audience and output format. Test the same prompt on several distinct synthetic inputs and record unsupported additions, omissions, and format failures. Change one field at a time and repeat with the same model version and source set. This is a local evaluation procedure derived from the vendor advice to test prompt behavior systematically; it has not been evaluated as a specific orthopedic intervention [@openai2026prompt].

### Evidence on prompt choice and limits

Wang et al. extracted 34 recommendations from an AAOS osteoarthritis guideline and compared four prompt types (input–output, zero-shot chain-of-thought, performed chain-of-thought, and reflection-of-thought) across nine model configurations. Each item was asked five times: 170 questions per prompt, 680 per model configuration. The highest overall recommendation-strength match was 62.9% for web GPT-4 with reflection-of-thought; among eight strong recommendations, that configuration matched 77.5% of its 40 repeated responses, while the simple input–output prompt matched 30% in the same subgroup (Results, Fig. 3a). Yet prompt rankings changed across models; for some GPT-3.5 configurations simple input–output performed best. Repeated-answer reliability varied greatly. This is direct orthopedic evidence that prompt wording can change a measured output but does not yield a universally best template, nor establish clinical benefit [@wang2024prompt; @aaos2021knee].

Széll et al. compared model answers to 34 orthopaedic anaesthesia questions with and without supplied guidelines; for one tested model, guideline augmentation increased a pairwise preference score from 79.4% to 91.2% according to the abstract. The responses were evaluated by an LLM judge informed by the same guideline material, and the authors say independent human validation is still needed. Treat this as evidence about that evaluation setup, not proof of safer real-world perioperative decisions. The model/product names and outcomes are time-sensitive as of 2026-11-08 [@szell2026guideline].

Maharjan et al. tested prompting strategies on four medical benchmark datasets with open-source models. Their Scientific Reports article reported 72.6% MedQA accuracy and 81.7% on the medical MMLU subset for the best configuration, but these are benchmark question-answering results, not orthopedic patient care. It supports testing prompt strategies and configurations rather than presuming one phrasing works everywhere [@maharjan2024openmedlm].

The clinical-letter paper illustrates a simpler form of prompt specificity: its authors provided notes with core clinical details and asked for a letter to a patient and GP, then checked the first response. Even with that specified task and audience, the models omitted or inserted facts, and the authors observed that medical jargon was carried into letters. A more detailed prompt may address some formatting or readability issues, but the study does not demonstrate that prompt changes alone eliminate clinical errors [@caterson2024application].

### Model-specific guidance and a concrete template

As of 2026-11-08, OpenAI recommends clear instruction/context boundaries and testing prompt behavior across model snapshots; its reasoning-model guidance advises simple, direct prompts and says explicit “think step by step” requests may be unnecessary or counterproductive for reasoning models. Anthropic recommends clear tasks, relevant examples, and delimiters such as XML tags for complex inputs; Google describes clear instructions, examples, and iterative refinement for Gemini. The stable lesson is to specify the artifact and verify it. The exact technique is model- and version-dependent [@openai2026prompt; @openai2026reasoning; @anthropic2026prompt; @google2026prompt].

**Synthetic guideline-summary prompt (illustrative):** “Audience: orthopedic residents. Task: turn only the attached, approved excerpt from the AAOS knee osteoarthritis guideline into a table with population, recommendation, strength, and source sentence. Constraints: do not add recommendations from memory; write `not stated` when absent. Flag exclusions and publication date. End with five questions I must verify against the original guideline before teaching. Do not produce a patient-specific recommendation.” The original AAOS page supplies the actual population and exclusions; those should be copied from the source, not inferred by the model [@aaos2021knee].

**Synthetic abstract-editing prompt (illustrative):** “Task: improve English grammar in the supplied abstract. Constraints: preserve all numbers, effect sizes, directions, methods, and citations verbatim; mark any ambiguous sentence instead of guessing. Output: revised abstract followed by a change table with original phrase, revision, and reason.” The surgeon or author then compares every changed claim with the approved manuscript. The prompt defines a reviewable artifact; no cited paper establishes that the prompt guarantees factual preservation [@openai2026prompt].

### Misconceptions, trade-offs, and suggested visuals

1. **More elaborate prompting is always better.** Wang et al. found prompt rank depended on configuration; current OpenAI guidance differs for reasoning models [@wang2024prompt; @openai2026reasoning].
2. **A model's request for uncertainty is a calibrated probability.** The output can say “uncertain,” but no calibration or safety property follows unless measured in the task setting; the cited orthopedic prompt study measured agreement and repeatability, not calibrated clinical uncertainty [@wang2024prompt].
3. **A supplied guideline makes the answer correct.** Guideline-augmented prompting improved the measured LLM-judge preference in a particular anaesthesia study, but human assessment and source checking remain necessary [@szell2026guideline].
4. **The model is a source.** A model generates text; the AAOS guideline is the citable source for its own recommendation and scope [@aaos2021knee].

Suggested visual A: an annotated six-field prompt showing task, audience, source boundary, constraints, output, and review gate, explicitly labelled a conceptual design [@openai2026prompt; @anthropic2026prompt]. Suggested visual B: a table of Wang et al.'s prompt-by-model design and the two cited strong-recommendation percentages, with caption specifying the 34-item AAOS strength-rating task and five repetitions per item [@wang2024prompt]. Suggested visual C: a model-guidance comparison as of 2026-11-08, with current OpenAI, Anthropic, and Google recommendations, marked `\chk` in the report [@openai2026reasoning; @anthropic2026prompt; @google2026prompt].

```keytakeaways
- Define the task, source boundary, output, and reviewer.
- Prompt clarity improves inspectability, not source validity.
- Prompt effects vary by model and evaluation task.
- A supplied guideline still requires human source checking.
- Test prompts on held-out examples and record failures.
```

## Open questions / UNVERIFIED claims

- No original orthopedic outcome study was found in this group for AI-assisted journal-club agendas, case conferences, or checklists. They remain synthetic examples, not validated efficiency or learning interventions.
- The full text of Travis et al. was inaccessible through the publisher; the methods and numerical findings above are from its indexed original abstract, not independently checked tables.
- The full text of Széll et al. was blocked by a PMC browser check; the reported numbers and LLM-judge limitation are from the indexed original abstract. Do not reproduce more detailed claims without a readable original full text.
- Gan et al. report inconsistent orthopedic test means between abstract and Results, and an inconsistent mean difference within the Results. The discrepancy needs author clarification; avoid reporting a single test-score mean as settled [@gan2024integrating].
- Google’s official prompt-design page was visible in the official search index but its direct page returned an unsupported content type. Recheck during validation before using its model-specific claims [@google2026prompt].
- The six-field prompt and the task-review loop are proposed designs from the approved plan and source findings; neither has been prospectively validated as a package in orthopedic practice.
