# Asking AI Effectively in Orthopedic Practice — Research Notes

Web sources accessed **2026-11-08**. Time-sensitive facts carry **(verified Nov 2026)**. Citations are `[@bibkey]`.

<!-- Scope paragraph: audience, depth, what is in/out. -->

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

## 3. Prompt chaining: define the question, extract information, compare, critique, verify, and reach a human conclusion.

### Definition, mechanism, and evidence boundary

The six-step chain in the source plan is a **proposed teaching workflow**, not a tested orthopedic intervention. It divides an otherwise broad request into inspectable intermediate products: (1) clinician defines a bounded question and decision context; (2) AI extracts specified facts from supplied, identifiable source documents; (3) AI compares like-for-like options in a structured table; (4) AI critiques the table for omissions, contradictions and uncertainty; (5) clinician verifies important claims against original guidelines or papers; (6) clinician states the conclusion and its limits. Keep the source passages and human corrections attached to each intermediate product. The sequence is useful because a wrong extraction can be caught before it becomes a confident comparison, but extra calls also create latency and opportunities for context loss. OpenAI's official accuracy guide recommends splitting complex tasks and testing changes against known examples; it does not establish clinical effectiveness of this six-step sequence [@openai2026accuracy].

Chain-of-Verification (CoVe) is a narrower, original research method: draft response, generate verification questions, answer those questions independently of the draft, then revise. In the authors' Wikidata list task, Llama 65B few-shot precision rose from 0.17 to 0.36 with a two-step CoVe variant (Table 1); on closed-book MultiSpanQA, F1 rose from 0.39 to 0.48 with a factored variant (Table 2). The long-form biography FactScore rose from 55.9 to 71.4 for the factor-and-revise variant (Table 3). The tasks were general knowledge, not orthopedic care, and even the improved outputs contained errors. Its distinctive lesson is to ask verification questions independently, because simply asking the same model to approve its own draft may repeat the initial assertion [@dhuliawala2023verification].

An original hallucination study found that ChatGPT and GPT-4 could recognize 67% and 87% respectively of their own earlier errors when separately queried in three constructed QA datasets, yet their explanations of initial wrong answers could add new false claims. This supports a risk of **error propagation** through a chain, not a claim that any verification prompt is sufficient. Independent external evidence is required for a clinical claim [@zhang2023snowball]. A long-context study found that retrieval accuracy often worsened when the relevant information was placed in the middle rather than the beginning or end of context, on multi-document QA and key–value retrieval tasks; a chain should therefore carry forward concise, source-linked facts instead of assuming a large conversation will retain all details [@liu2024lostmiddle].

### Worked orthopedic example (synthetic and non-prescriptive)

Use a fictional adult with knee osteoarthritis solely to compare the *documented content* of an AAOS guideline with a fictional draft teaching note. Do not use the example to select treatment. The clinician supplies the relevant AAOS guideline section and asks: “Extract the target population, each recommendation's wording, strength, and cited page; answer `not stated` if absent.” The next prompt builds a comparison table from only those extracts, with separate columns for the guideline and the teaching note. A critique prompt lists mismatches, missing harms, unreported patient preferences, and any overstrong wording. The clinician then opens the AAOS original publication and checks population, recommendation wording, strength, publication date, and cited studies before concluding how to revise the teaching note. The AAOS guidelines index and full publication, rather than the generated table, are the authoritative evidence [@aaos2026guidelines] [@aaos2021kneeoa].

For a source audit, record a five-column ledger: generated claim; purported source and exact location; source's actual population/intervention/outcome or recommendation; verdict (supported, partly supported, unsupported, or unresolved); and human correction. If the original source cannot be opened, the verdict is unresolved, not “verified.” This is a proposed operational control informed by published citation-error studies, not a validated patient-safety protocol [@bhattacharyya2023fabricated] [@mccavitt2026hip].

### Trade-offs and misconceptions

- Splitting a request does not automatically improve truthfulness. CoVe's gains occurred in specified nonmedical benchmarks and model configurations [@dhuliawala2023verification].
- A model's self-critique is a *candidate error detector*; verification of a medical fact requires a retrievable original source and a human reading of it [@openai2026truth] [@gravel2023fake].
- The clinician must check whether a summary changed a guideline's recommendation strength or omitted its target population. The AAOS explicitly says its CPG is not a fixed protocol and care depends on independent clinical judgment [@aaos2021hipfx].
- The chain must not silently turn a generic vignette into patient-specific advice. The report should use only synthetic cases and discuss care decisions as evaluation examples [@dagher2024guidelines].

### Suggested visuals

1. Native conceptual six-stage chain: clinician question → source-bounded extraction → structured comparison → critique → original-source verification → clinician conclusion. Put a human review gate after extraction and before the conclusion. Source for the instructional sequence: supplied plan; for the independent verification design: Dhuliawala et al., Section 3 [@dhuliawala2023verification].
2. Error-propagation table: false extracted detail, how it contaminates comparison and critique, source check that catches it. Use illustrative, clearly synthetic text and no quantitative claim [@zhang2023snowball].
3. Evidence table with CoVe's Table 1, 2, and 3 figures and an explicit “non-clinical benchmarks” column [@dhuliawala2023verification].

```keytakeaways
- The six-step orthopedic chain is a proposed workflow, not a validated intervention.
- Each intermediate product needs source links and a review point.
- Independent questions reduce some hallucinations on nonmedical benchmarks.
- AI self-critique cannot replace reading the original clinical source.
- The clinician owns the final interpretation and its uncertainty.
```

## 4. Preserving clinical reasoning in resident education: think first, challenge AI, check evidence, and decide independently.

### What the sequence means

The plan's “think first” sequence is a **pedagogical safeguard**: a resident records an initial differential or explanation and the evidence for it before viewing AI output; then compares disagreements, challenges both answers with original evidence, and records a final independent rationale for faculty review. The intended outcome is preserved reasoning, not just a better-looking answer. It has not been tested as a full sequence in orthopedic residency. The reasoning target should be measured separately from factual quiz scores, scientific writing quality, patient outcomes, or confidence [@gan2024integrating] [@kumar2025writing] [@goh2024diagnostic].

For a supervised exercise, give a synthetic orthopedic vignette and ask the resident to list key features, plausible alternatives, discriminating findings, and one uncertainty before seeing the AI response. After viewing it, ask which suggestions were already considered, which are genuinely new, which conflict with the source material, and how the guideline or paper resolves the dispute. A faculty member reviews the before/after rationale. This is a *proposed instructional design*, not an established study outcome. It builds on structured reflection studies in general medical education: one trial with 46 fourth-year medical students found a delayed one-week diagnostic accuracy advantage for structured reflection (mean 0.66 versus 0.48 for differential diagnosis and 0.52 for immediate diagnosis; Results), while an earlier study of 36 internal-medicine residents found reflection improved accuracy on similar cases after an induced availability bias (Results). Neither tested AI or orthopedic learners [@mamede2012reflection] [@mamede2010availability]. Another randomized availability-bias experiment found reflection did **not** repair all induced errors, so “reflect” should not be treated as a guarantee [@li2020availability].

### Orthopedic education evidence

Gan et al. randomized 129 third-year undergraduate medical students; 110 completed follow-up after a two-week intervention. The ChatGPT learning group scored 141.20 (SD 26.68) versus 130.80 (SD 25.56) in the control group on an orthopedic test (P=.04; abstract/Results). This is an educational test outcome, not a measure of independent reasoning or patient care. In a separate MCQ evaluation, the model answered 742 of 1,051 questions correctly (70.60%), with lower accuracy on case-analysis items (83 of 142; 58.5%). The single-center undergraduate setting, short intervention, attrition, and exam-based endpoints limit transfer to orthopedic residency [@gan2024integrating].

Kumar et al. used a one-cohort, two-phase quasi-experiment among 36 orthopedic residents: six weeks of writing without AI after structured training, followed by six weeks writing a different article with ChatGPT. Three senior researchers scored work on six domains. In their Table 1, article-structure understanding improved from 3.1±0.8 to 4.3±0.6, writing technique from 2.7±0.9 to 4.4±0.6, and academic language from 2.6±1.0 to 4.6±0.5 (all P<.001). Differences in identifying research problems (2.9±0.7 versus 3.0±0.7; P=.210), knowledge of research types (3.0±0.8 versus 3.2±0.7; P=.150), and understanding methods (2.8±0.9 versus 3.1±0.8; P=.080) were not statistically significant. The fixed order, different article topics, no concurrent control, and same-person learning effects make causal attribution uncertain; the result supports language/structure assistance more directly than critical reasoning gains [@kumar2025writing].

Mendiratta et al. tested ChatGPT on 2022 AAOS Orthopaedic In-Training Examination questions, starting a new chat for each item, and reported 48.3% overall success (abstract/Results). This is a snapshot of a particular model and exam; it shows that fluent stepwise explanation can coexist with informational fallacies. Exam-answer accuracy is neither a learning outcome nor a patient-care endpoint [@mendiratta2025oite]. These exam results and Gan's MCQ results differ substantially because they used different questions, model versions, presentation and study designs, so they should not be presented as a single accuracy estimate [@gan2024integrating] [@mendiratta2025oite].

### Physician-plus-AI evidence and the timing question

Goh et al.'s JAMA Network Open randomized trial involved 50 attending and resident physicians in internal medicine, family medicine, or emergency medicine, given up to six clinical vignettes. Their primary diagnostic-reasoning rubric yielded a median 76% for physicians with GPT-4 and 74% with conventional resources (adjusted difference 2 percentage points, 95% CI −4 to 8; P=.60); an exploratory LLM-alone comparison scored higher than conventional-resource physicians by 16 points (95% CI 2 to 30; P=.03). The authors explicitly caution that curated vignettes do not cover interviewing, data gathering, or real clinical impact. This is evidence against assuming that simply offering an AI tool improves clinician reasoning; it is not an orthopedic trial [@goh2024diagnostic].

In a separate peer-reviewed Nature Medicine randomized trial of 92 generalist physicians on five simulated management cases, Goh et al. found GPT-4 assistance raised expert-rubric scores by an adjusted 6.5 percentage points (95% CI 2.7 to 10.2; P<.001), while adding 119.3 seconds per case on average (95% CI 17.4 to 221.2; P=.02). The outcomes and case types differ from the diagnostic trial; both are compatible with task- and workflow-dependent effects, not a universal benefit or harm. The study asked for validation in real clinical practice [@goh2025management].

Everett et al. compared collaborative AI-first and AI-second-opinion workflows among 70 clinicians, using six diagnostic vignettes and blinded expert rubric scoring. Mean accuracy was 85% (AI-first), 82% (AI-second), and 75% (conventional resources); both AI workflows improved over conventional resources, but the overall difference between AI-first and AI-second was not significant (P=.22, Fig. 4). This **does not validate** “think first” as the clinically superior sequence. A clinician-first step can still serve the narrower educational purpose of eliciting a resident's initial reasoning for feedback. The study was exploratory and vignette based, not orthopedic or a resident-learning trial [@everett2026teammate].

The risk is not only that AI may fail to help. In Qazi et al.'s randomized vignette trial, 44 physicians after AI-literacy training were exposed either to error-free or deliberately erroneous ChatGPT-4o suggestions across six cases; the erroneous-suggestion group had mean diagnostic reasoning accuracy 73.3% versus 84.9% in controls (adjusted difference −14.0 points, 95% CI −18.9 to −9.1; abstract/Results). This is a simulated, non-orthopedic setting, but it shows why independent pre-AI reasoning and source checking are plausible safeguards requiring their own validation [@qazi2026bias].

### Suggested visuals

1. Resident/faculty loop: initial rationale → AI second opinion → discrepancy table → original evidence → revised rationale → faculty feedback. Label this as proposed pedagogy and cite component research [@mamede2012reflection] [@everett2026teammate].
2. Evidence matrix separating endpoints: orthopedic undergraduate MCQ score [@gan2024integrating], resident writing rubric [@kumar2025writing], OITE model answer accuracy [@mendiratta2025oite], general-medicine physician reasoning [@goh2024diagnostic] [@goh2025management], and clinician-AI workflow timing [@everett2026teammate].
3. A small results figure comparing 76% versus 74% in the diagnostic trial only if its adjusted effect and uncertainty are shown; a separate panel for the 6.5-point management effect to avoid combining different rubrics [@goh2024diagnostic] [@goh2025management].

```keytakeaways
- Think-first is a teaching safeguard; its orthopedic learning effect is untested.
- Better MCQ scores, writing, and clinical reasoning are different outcomes.
- Simply adding AI did not improve physicians' diagnostic rubric scores in one trial.
- Collaborative workflow design changed results in later vignette trials.
- Residents must expose, test, and explain disagreements with AI.
```

## 5. AI output as a starting point rather than a source: locate important claims and check original guidelines and papers.

### Claim and citation audit mechanism

Treat an AI answer as a draft set of claims. Classify each sentence as definition, factual observation, numerical claim, causal/therapeutic inference, recommendation, or bibliographic citation. For a guideline summary, record issuing body, exact guideline edition and date, target population, recommendation wording, strength/quality of evidence, exceptions, and the page or section. For a cited paper, first check existence and bibliographic identity (title, authors, year, DOI/PMID), then read methods and results to see whether the study's patients, intervention, comparator, outcome, and uncertainty actually support the generated sentence. Existence alone does not establish support. The AAOS official guidelines index is the starting point for finding the current source, and AAOS itself says its guidelines do not replace independent clinical judgment [@aaos2026guidelines] [@aaos2021hipfx].

The audit categories should be **supported**, **partly supported**, **contradicted**, **no source found**, and **source not accessible**. Correct or remove the claim when it is contradicted or no source is found; retain a visible uncertainty label when the source cannot be read. Bibliographic checks can be taught with a synthetic paragraph containing one valid AAOS citation, one mismatched DOI, and one source that exists but studies a different population. This exercise is illustrative, not a claim about any actual patient's treatment [@bhattacharyya2023fabricated] [@gravel2023fake].

### Direct evidence that fluent medical text is not a reliable reference list

Bhattacharyya et al. prompted ChatGPT-3.5 to generate 30 short medical papers and checked 115 generated references against bibliographic indexes. In their Results, 47% were fabricated, 46% existed but had inaccuracies, and only 7% were fully authentic and accurate. The experiment tested a 2023 model and prompt set, so these percentages are not a current estimate for every model or tool [@bhattacharyya2023fabricated]. Gravel et al. asked 20 medical questions in February 2023; experts rated 17 answers, finding major errors in five and minor errors in seven, while 41 of 59 evaluated references (69%) were fabricated (abstract/Results). The reference evaluation was modified after early fabrication was noticed; it is a second early-model demonstration rather than a universal rate [@gravel2023fake].

More directly in orthopedics, McCavitt et al. tested ChatGPT-4o mini with prompts derived from 19 recommendations of the AAOS hip fracture CPG, across general, patient, and physician wording. Four graders produced 228 advice responses and 228 reference requests (October–November 2024). In Results/Table I–III, 76.3% of advice responses aligned with the guideline recommendation and 88.2% were rated excellent for clarity; nevertheless, of 2,556 generated citations, just 1.1% overlapped with AAOS CPG references and 7.9% were fabricated. Among PubMed-indexed citations, 91.0% had incorrect PMIDs. Accuracy for strong recommendations was 112/132 (84.8%) but only 20/36 (55.6%) for limited-strength recommendations. The apparent clarity/accuracy gap is specific to this model, guideline, rubric, and prompt design, and it shows why both the claim **and its evidence** must be checked [@mccavitt2026hip] [@aaos2021hipfx].

Dagher et al. tested ChatGPT-4 recommendations on 100 de-identified single-diagnosis orthopedic vignettes spanning ten conditions with corresponding AAOS guidelines. The model's plans aligned with CPGs in 90/100 cases and with the treating surgeon's plan in 78/100, but the paper's qualitative review identified failures in interpreting severity, patient factors, and contraindications. Agreement with a broad CPG can permit multiple acceptable plans, so disagreement with one surgeon is not necessarily an error; conversely, broad alignment does not certify patient-specific appropriateness. The paper used representative public images rather than patient images and one model/prompt snapshot. This supports a source- and context-aware audit, not standalone clinical use [@dagher2024guidelines].

OpenAI's current help guidance (accessed 2026-11-08) explicitly warns that plausible responses may contain fabricated studies and references and advises checking important claims against reliable sources. It is a product limitation statement, not proof that any specific answer is wrong [@openai2026truth].

### Worked claim audit (synthetic)

An AI-generated teaching note says, “The AAOS hip-fracture guideline requires the same operation in every older adult.” Mark this as a recommendation claim; locate the AAOS guideline and its exact population and recommendation; check whether the statement overstates a conditional or limited recommendation; note alternatives and individualized factors; then rewrite the sentence in a way that reflects the source. The illustration intentionally avoids choosing an operation. An AAOS guideline is a synthesis of evidence with recommendation strengths and an explicit disclaimer against fixed protocols [@aaos2021hipfx].

### Suggested visuals

1. Citation-verification flow: source exists? → identity correct? → methods/results applicable? → supports the exact claim? → clinical interpretation. Cite primary citation-error studies and AAOS source hierarchy [@bhattacharyya2023fabricated] [@mccavitt2026hip] [@aaos2021hipfx].
2. Source-audit table with one *synthetic* supported claim, one mismatched source, and one unverified claim; mark the examples as invented for teaching.
3. Evidence table of the three citation studies, preserving model/version, prompt task, denominator, fabricated versus inaccurate distinction, and study date [@bhattacharyya2023fabricated] [@gravel2023fake] [@mccavitt2026hip].

```keytakeaways
- A plausible answer is a draft claim, not evidence.
- Verify publication identity and whether it supports the exact statement.
- Guideline date, population, recommendation strength, and exceptions matter.
- Orthopedic studies found clear answers with incorrect or fabricated citations.
- Clinical interpretation remains a clinician's responsibility.
```

## Open questions / UNVERIFIED claims

### Group a
- No original orthopedic outcome study was found in this group for AI-assisted journal-club agendas, case conferences, or checklists. They remain synthetic examples, not validated efficiency or learning interventions.
- The full text of Travis et al. was inaccessible through the publisher; the methods and numerical findings above are from its indexed original abstract, not independently checked tables.
- The full text of Széll et al. was blocked by a PMC browser check; the reported numbers and LLM-judge limitation are from the indexed original abstract. Do not reproduce more detailed claims without a readable original full text.
- Gan et al. report inconsistent orthopedic test means between abstract and Results, and an inconsistent mean difference within the Results. The discrepancy needs author clarification; avoid reporting a single test-score mean as settled [@gan2024integrating].
- Google’s official prompt-design page was visible in the official search index but its direct page returned an unsupported content type. Recheck during validation before using its model-specific claims [@google2026prompt].
- The six-field prompt and the task-review loop are proposed designs from the approved plan and source findings; neither has been prospectively validated as a package in orthopedic practice.

### Group b
- No original trial was found testing the source plan's complete six-step ASK chain in orthopedic practice; present it as a proposed workflow only.
- No original orthopedic-residency study was found testing the complete “think first → AI → compare → verify → decide” sequence for independent reasoning or patient outcomes; present it as proposed pedagogy only.
- CoVe's non-clinical benchmark gains and long-context findings should not be recast as measured improvements in orthopedic safety.
- Product guidance and the AAOS guidelines index were accessed 2026-11-08; any claim that a specific page is the *latest* guideline edition should be rechecked during report validation.

## Practical-tool addendum (2026-11-08)

The source plan explicitly names ChatGPT, Gemini, and Claude for Level 1. Their current official help pages document conversational text assistance and document-upload/analysis paths: [ChatGPT capabilities](https://help.openai.com/en/articles/9260256-chatgpt-capabilities-overview) [@openai2026chatgptcapabilities], [Gemini file analysis](https://support.google.com/gemini/answer/14903178?hl=en) [@google2026geminifiles], and [Claude file uploads](https://support.claude.com/en/articles/8241126-upload-files-to-claude) [@anthropic2026claudefiles]. The report's tool-to-task table and copy-ready journal-club prompt are **illustrative procedures**, not comparative product performance or measured orthopedic benefit. The journal-club output is a checked agenda plus discrepancy list, with every number returned to the original paper. The exact product settings and file permissions must be checked for the actual user account.
