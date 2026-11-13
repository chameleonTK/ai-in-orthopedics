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

The plan's “think first” sequence is a **pedagogical safeguard**: a resident records an initial differential or explanation and the evidence for it before viewing AI output; then compares disagreements, challenges both answers with original evidence, and records a final independent rationale for faculty review. The intended outcome is preserved reasoning, not just a better-looking answer. It has not been tested as a full sequence in orthopedic residency. The reasoning target should be measured separately from factual quiz scores, scientific writing quality, patient outcomes, or confidence [@gan2024education] [@kumar2025writing] [@goh2024diagnostic].

For a supervised exercise, give a synthetic orthopedic vignette and ask the resident to list key features, plausible alternatives, discriminating findings, and one uncertainty before seeing the AI response. After viewing it, ask which suggestions were already considered, which are genuinely new, which conflict with the source material, and how the guideline or paper resolves the dispute. A faculty member reviews the before/after rationale. This is a *proposed instructional design*, not an established study outcome. It builds on structured reflection studies in general medical education: one trial with 46 fourth-year medical students found a delayed one-week diagnostic accuracy advantage for structured reflection (mean 0.66 versus 0.48 for differential diagnosis and 0.52 for immediate diagnosis; Results), while an earlier study of 36 internal-medicine residents found reflection improved accuracy on similar cases after an induced availability bias (Results). Neither tested AI or orthopedic learners [@mamede2012reflection] [@mamede2010availability]. Another randomized availability-bias experiment found reflection did **not** repair all induced errors, so “reflect” should not be treated as a guarantee [@li2020availability].

### Orthopedic education evidence

Gan et al. randomized 129 third-year undergraduate medical students; 110 completed follow-up after a two-week intervention. The ChatGPT learning group scored 141.20 (SD 26.68) versus 130.80 (SD 25.56) in the control group on an orthopedic test (P=.04; abstract/Results). This is an educational test outcome, not a measure of independent reasoning or patient care. In a separate MCQ evaluation, the model answered 742 of 1,051 questions correctly (70.60%), with lower accuracy on case-analysis items (83 of 142; 58.5%). The single-center undergraduate setting, short intervention, attrition, and exam-based endpoints limit transfer to orthopedic residency [@gan2024education].

Kumar et al. used a one-cohort, two-phase quasi-experiment among 36 orthopedic residents: six weeks of writing without AI after structured training, followed by six weeks writing a different article with ChatGPT. Three senior researchers scored work on six domains. In their Table 1, article-structure understanding improved from 3.1±0.8 to 4.3±0.6, writing technique from 2.7±0.9 to 4.4±0.6, and academic language from 2.6±1.0 to 4.6±0.5 (all P<.001). Differences in identifying research problems (2.9±0.7 versus 3.0±0.7; P=.210), knowledge of research types (3.0±0.8 versus 3.2±0.7; P=.150), and understanding methods (2.8±0.9 versus 3.1±0.8; P=.080) were not statistically significant. The fixed order, different article topics, no concurrent control, and same-person learning effects make causal attribution uncertain; the result supports language/structure assistance more directly than critical reasoning gains [@kumar2025writing].

Mendiratta et al. tested ChatGPT on 2022 AAOS Orthopaedic In-Training Examination questions, starting a new chat for each item, and reported 48.3% overall success (abstract/Results). This is a snapshot of a particular model and exam; it shows that fluent stepwise explanation can coexist with informational fallacies. Exam-answer accuracy is neither a learning outcome nor a patient-care endpoint [@mendiratta2025oite]. These exam results and Gan's MCQ results differ substantially because they used different questions, model versions, presentation and study designs, so they should not be presented as a single accuracy estimate [@gan2024education] [@mendiratta2025oite].

### Physician-plus-AI evidence and the timing question

Goh et al.'s JAMA Network Open randomized trial involved 50 attending and resident physicians in internal medicine, family medicine, or emergency medicine, given up to six clinical vignettes. Their primary diagnostic-reasoning rubric yielded a median 76% for physicians with GPT-4 and 74% with conventional resources (adjusted difference 2 percentage points, 95% CI −4 to 8; P=.60); an exploratory LLM-alone comparison scored higher than conventional-resource physicians by 16 points (95% CI 2 to 30; P=.03). The authors explicitly caution that curated vignettes do not cover interviewing, data gathering, or real clinical impact. This is evidence against assuming that simply offering an AI tool improves clinician reasoning; it is not an orthopedic trial [@goh2024diagnostic].

In a separate peer-reviewed Nature Medicine randomized trial of 92 generalist physicians on five simulated management cases, Goh et al. found GPT-4 assistance raised expert-rubric scores by an adjusted 6.5 percentage points (95% CI 2.7 to 10.2; P<.001), while adding 119.3 seconds per case on average (95% CI 17.4 to 221.2; P=.02). The outcomes and case types differ from the diagnostic trial; both are compatible with task- and workflow-dependent effects, not a universal benefit or harm. The study asked for validation in real clinical practice [@goh2025management].

Everett et al. compared collaborative AI-first and AI-second-opinion workflows among 70 clinicians, using six diagnostic vignettes and blinded expert rubric scoring. Mean accuracy was 85% (AI-first), 82% (AI-second), and 75% (conventional resources); both AI workflows improved over conventional resources, but the overall difference between AI-first and AI-second was not significant (P=.22, Fig. 4). This **does not validate** “think first” as the clinically superior sequence. A clinician-first step can still serve the narrower educational purpose of eliciting a resident's initial reasoning for feedback. The study was exploratory and vignette based, not orthopedic or a resident-learning trial [@everett2026teammate].

The risk is not only that AI may fail to help. In Qazi et al.'s randomized vignette trial, 44 physicians after AI-literacy training were exposed either to error-free or deliberately erroneous ChatGPT-4o suggestions across six cases; the erroneous-suggestion group had mean diagnostic reasoning accuracy 73.3% versus 84.9% in controls (adjusted difference −14.0 points, 95% CI −18.9 to −9.1; abstract/Results). This is a simulated, non-orthopedic setting, but it shows why independent pre-AI reasoning and source checking are plausible safeguards requiring their own validation [@qazi2026bias].

### Suggested visuals

1. Resident/faculty loop: initial rationale → AI second opinion → discrepancy table → original evidence → revised rationale → faculty feedback. Label this as proposed pedagogy and cite component research [@mamede2012reflection] [@everett2026teammate].
2. Evidence matrix separating endpoints: orthopedic undergraduate MCQ score [@gan2024education], resident writing rubric [@kumar2025writing], OITE model answer accuracy [@mendiratta2025oite], general-medicine physician reasoning [@goh2024diagnostic] [@goh2025management], and clinician-AI workflow timing [@everett2026teammate].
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

- No original trial was found testing the source plan's complete six-step ASK chain in orthopedic practice; present it as a proposed workflow only.
- No original orthopedic-residency study was found testing the complete “think first → AI → compare → verify → decide” sequence for independent reasoning or patient outcomes; present it as proposed pedagogy only.
- CoVe's non-clinical benchmark gains and long-context findings should not be recast as measured improvements in orthopedic safety.
- Product guidance and the AAOS guidelines index were accessed 2026-11-08; any claim that a specific page is the *latest* guideline edition should be rechecked during report validation.
