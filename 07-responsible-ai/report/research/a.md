## Privacy before prompting: identifiable patient information, imaging and metadata, de-identification limits, synthetic cases, and aggregate data.

### Scope and definitions

Thai PDPA Section 6 defines personal data by whether information can identify a living person directly or indirectly. The act separately defines a data controller as the person or entity deciding collection, use, or disclosure, and a processor as one acting on the controller's instructions. Section 22 limits collection to what is necessary for a lawful purpose; Section 23 addresses notice of purposes, retention, recipients, and controller contact details. Section 26 lists health, disability, genetic, and biometric data among sensitive categories and sets a general explicit-consent rule with specified exceptions, including particular care and research circumstances. These provisions require a use-case analysis; they do not amount to an absolute statutory rule that every AI prompt containing health information is forbidden or that a product is compliant because a patient name was deleted. The source plan's “privacy before prompt” prohibition on identifiable data in public AI is a conservative teaching rule, not a quotation of the act. Statutory text checked against the Thai Government Gazette on 2026-11-08. [@government2019pdpa]

For clinical notes, direct identifiers include names, patient numbers, birth dates, contacts, and exact admission or operation details. Indirect identifiers can arise from a rare condition, unusual implant or procedure, location, event date, or a combination of age, sex, and timeline. Whether these allow identification depends on the recipients' other information and the sharing context, not on a universal list. NIST SP 800-188 emphasizes context, disclosure-risk assessment, the sharing model, and re-identification testing; masking obvious fields alone need not suffice. NIST guidance is a technical analogy from government datasets, not Thai legal authority. [@government2019pdpa; @garfinkel2023deidentifying]

### Image and metadata de-identification mechanism

DICOM PS3.15 Annex E explicitly warns that following an attribute confidentiality profile does not guarantee removal of all identifying information from an image object. It requires considering purpose, recipients, sharing method, applicable law, and residual re-identification risk. A reviewer should work through these steps: (1) identify every file and derivative, including screenshots and exported PNGs; (2) inspect patient and study metadata, private attributes, dates, UIDs, structured reports, graphics, and overlays; (3) apply the relevant DICOM Basic Application Level Confidentiality Profile and chosen options; (4) inspect pixels for burned-in identifiers and, if needed, apply Clean Pixel Data and Clean Recognizable Visual Features options; (5) assess retained anatomical features and linkage to outside data; (6) test a sample of transformed files, document what was retained, and obtain the required data-governance approval for the proposed recipient and purpose. DICOM states that the technical profile is part of a broader process and is not a legal determination. Current online standard checked 2026-11-08. [@dicom2026confidentiality]

For a synthetic orthopedic teaching package, a plain-text radiograph report might have no name yet still carry an exact procedure date and unusual operative history. A DICOM radiograph can contain text or metadata not visible in a screenshot; a screenshot can also contain burned-in identifiers or workstation labels. A head CT or MRI can preserve facial geometry after names and metadata are removed. These are distinct mechanisms, so removing the header is not a sufficient universal procedure. [@dicom2026confidentiality; @patel2023anonymization]

Patel and colleagues studied 57 head CT scans from The Cancer Imaging Archive and compared four facial anonymization algorithms against four recognition systems. Their Table 4 reports all 57 originals matched to themselves. Under VGG-Face, AFNI defacing still yielded 42/57 matches, while FSL BET and AFNI 3Dskullstrip yielded 5/57 and 4/57, respectively; the figures varied greatly by recognition algorithm. This demonstrates that transformation method and attack model matter. The study's head CT and face-recognition setup is not a measured re-identification rate for limb radiographs or ordinary orthopedic records. The authors did not assess whether anatomical changes would compromise downstream clinical analyses. [@patel2023anonymization]

### Synthetic, summarized, and aggregate alternatives

For a teaching prompt, create a case independently: for example, “a fictional older adult with a displaced femoral neck fracture and no actual dates, images, or records.” Label it synthetic. Replacing a patient's name with “Patient A” while retaining the source case's detailed timeline is pseudonymization or redaction, not necessarily a synthetic case. NIST lists synthetic data, protected enclaves, query interfaces, and de-identified releases as different sharing models; each has different utility and disclosure trade-offs. It recommends evaluating goals and release risk, not assuming any one model is automatically safe. [@garfinkel2023deidentifying]

An anonymous summary should include only the information necessary for the task. An aggregate table can still reveal a person if cells are small or combined with external information; its release context requires review. No numeric cell-size threshold is asserted here because the Thai act, NIST guidance, and institutional policy need to be applied to the specific dataset and release. Synthetic cases made from scratch eliminate the need to disclose actual patient details for a teaching demonstration, though generated outputs still require clinical fact-checking. [@garfinkel2023deidentifying; @who2024multimodal]

### Data-flow and approval before product selection

Before uploading an actual clinical or research record to any AI service, document the task and data items, purpose and lawful basis, the controller and any processor, recipients and sub-processors, storage location and transfers, retention/deletion behavior, access controls, audit trail, and institutional authorizations. The PDPA's controller/processor definitions and Sections 22–23 make purpose, necessity, recipient, and retention questions concrete; WHO guidance identifies confidentiality and lawful processing as major issues for health-oriented large multimodal models. A vendor privacy statement or account setting is a separate evidence source and cannot replace the controller's analysis. Product terms change and were intentionally not asserted here. [@government2019pdpa; @who2024multimodal]

In a fictional orthopedic scenario, a surgeon needs a resident quiz on fixation versus arthroplasty. The low-exposure path is to prompt with a wholly fictional case and a verified guideline excerpt, then check the generated questions against the original guideline. If a real image or operative note is proposed, the department must stop at the data-governance gate and assess legal basis, ethics or institutional permission, de-identification, recipient, and product terms before transfer. This workflow is a proposed practical safeguard; no study here measures its clinical effect. [@government2019pdpa; @dicom2026confidentiality; @aaos2021hipfractures]

### Misconceptions, limits, and disagreements

- “No name means anonymous” is false under the PDPA's direct-or-indirect identifiability concept and the DICOM warning about remaining identifiers. [@government2019pdpa; @dicom2026confidentiality]
- The DICOM Basic Profile does not guarantee anonymity; DICOM's explicit caution and residual matches in head CT experiments explain why. [@dicom2026confidentiality; @patel2023anonymization]
- A synthetic dataset is not automatically risk-free; NIST still calls for assessment of generation and release context. [@garfinkel2023deidentifying]
- A head CT face-recognition experiment cannot establish the same risk magnitude for every orthopedic X-ray. [@patel2023anonymization]
- Consent, statutory exceptions, and institutional permissions are separate questions. The source plan's no-identifiable-data-in-public-AI instruction is prudent training advice, not the complete wording of Thai law. [@government2019pdpa]

```keytakeaways
- Identifiability includes indirect clues, not only names.
- DICOM metadata cleaning does not prove image anonymity.
- Inspect pixels, overlays, context, and residual linkage.
- Use genuinely synthetic cases for demonstrations.
- Route real-data transfers through institutional governance.
- Product terms do not replace legal and clinical review.
```

### Suggested visuals

1. Synthetic information-flow diagram: clinical note or image → identify direct/indirect identifiers → DICOM/text inspection → purpose-and-recipient review → authorized transfer or synthetic alternative. Cite Thai PDPA Sections 6, 22–23, 26 and DICOM Annex E. This is a conceptual workflow, not a validated protocol. [@government2019pdpa; @dicom2026confidentiality]
2. Risk-utility comparison table: fictional case, redacted real note, de-identified DICOM, aggregate data, protected enclave. Columns: what is retained, residual risk, suitable teaching use, approval needed. Populate only with qualitative distinctions from NIST and DICOM. [@garfinkel2023deidentifying; @dicom2026confidentiality]
3. Evidence chart or table: Patel Table 4's 57 head CT scans and method-specific match counts, explicitly labelled head CT and recognition-system dependent. Do not generalize to limb imaging. [@patel2023anonymization]

## Evidence before answers: source verification, citation checking, unsupported claims, and uncertainty.

### Definition and step-by-step claim audit

A language-model answer is a generated artifact, not a primary scientific source. An evidence claim is an assertion whose truth or clinical applicability depends on external data, such as a treatment effect, numerical risk, guideline recommendation, cited study result, or safety statement. A bibliographic citation has two independent questions: Does the work exist with correct metadata? Does that work support this exact assertion? The ICMJE's current January 2026 recommendations say authors should cite original research where possible, verify references against bibliographic or original sources, and be able to attest that references support associated statements. AI-generated material is not acceptable as the primary source. This guidance was checked on 2026-11-08; journal-specific rules may differ. [@icmje2026references; @icmje2026ai]

Practical audit: (1) split an AI paragraph into atomic claims; (2) label each as bibliographic, numerical, guideline, interpretive, or patient-relevant; (3) search the exact title/DOI/PMID in PubMed or the publisher and correct metadata; (4) open the original paper or issuing body's guideline; (5) locate the method, population, intervention/comparator, outcome, result, and limits, preferably with a table or section locator; (6) decide whether it supports the exact wording and strength; (7) mark supported, qualified, unsupported, or unverified; (8) revise or remove the claim, then have a human approve its intended use. This operational sequence is synthesized from ICMJE recommendations and the cited failure studies, not a prospectively validated orthopedic intervention. [@icmje2026references; @gravel2023fake; @mccavitt2026miscites]

For guidelines, verify the issuing organization, edition/date, target population, exact recommendation, strength or option status, and stated harms and qualifiers. The original AAOS Management of Hip Fractures in Older Adults guideline is an example: it recommends arthroplasty over fixation for unstable/displaced femoral neck fractures with strong strength, but says total hip arthroplasty may offer functional benefit over hemiarthroplasty in properly selected patients at the cost of increased complications, with moderate strength. The latter cannot be paraphrased as “AAOS strongly recommends total hip arthroplasty for everyone.” This is a source-verification illustration, not a patient-specific recommendation. [@aaos2021hipfractures]

### Original evidence on fabricated or inaccurate references

Gravel et al. asked ChatGPT-3.5 20 medical questions in February 2023, then requested references. They evaluated the first three per answer (59 references total) and found 41/59 (69%) fabricated. Seventeen expert raters supplied answer-quality assessments, with median 60% (IQR 50–85%), and found 5 major and 7 minor factual errors among 17 assessed answers (abstract and Methods/Results). This study shows that plausible prose and reference formatting do not establish validity, but its old model, small sample, and mixed specialties cannot characterize current orthopedic systems. [@gravel2023fake]

Bhattacharyya et al. prompted ChatGPT-3.5 on 12 April 2023 to write 30 short biomedical papers (including orthopedic topics among prompt categories) with at least three Medline-indexed references. The authors checked 115 generated references against Medline, Google Scholar, and the Directory of Open Access Journals; 47% were fabricated, 46% real but inaccurate, and 7% real and accurate (abstract, Methods, Results). The outcome is reference authenticity/metadata under those prompts, not clinical answer accuracy. [@bhattacharyya2023fabricated]

Schwartzman et al. tested ChatGPT-3.5 on 17 total-knee and 16 total-hip arthroplasty patient questions supplied by fellowship-trained surgeons. Of 109 cited sources, 39 (36%) could be directly traced to an existing publication; seven of those were duplicates, leaving 32 unique traceable sources. Surgeons rated medical accuracy 4.4/6 and completeness 1.92/3 on average (abstract and Results). The relatively favorable response rating alongside poor source traceability is the within-study reason to audit answer content and citations separately. Do not treat a 4.4/6 mean as a clinical outcome or claim that 64% were all wholly invented; the study's category was inaccurate or untraceable. [@schwartzman2025unreliable]

McCavitt et al. queried the ChatGPT-4o mini public interface with three perspectives on 19 AAOS hip-fracture recommendations, using four independent graders in October–November 2024. The 228 treatment responses were graded 76.3% concordant with the guideline and 88.2% excellent for clarity. A separate 228 reference-request responses yielded 2,556 cited publications: 7.9% were classified fabricated (not PubMed-indexed under the study definition), 1.1% exactly overlapped AAOS CPG references, and among PubMed-indexable references many metadata fields were erroneous (abstract; Methods; Tables I–III). A low exact overlap does not by itself prove invalidity because other real studies could support a point, but the frequent field errors require checking. The authors reported only 55.6% concordance for limited-strength recommendations versus 84.8% for strong recommendations (Table I), reinforcing the need to preserve recommendation strength. The study did not test patient outcomes. [@mccavitt2026miscites]

These studies disagree numerically on fabrication frequency because they tested different models, dates, prompts, specialties, reference definitions, and denominators. There is no valid cross-study improvement rate here. Some studies found answers that clinicians rated useful or clear even when citations were wrong, which means response quality and source fidelity are different endpoints. The 2026 GPT-5 AAOS-citation study appeared in PubMed search results but its full text was inaccessible through the approved source reader, so it is recorded under UNVERIFIED rather than used for an effect estimate. [@gravel2023fake; @bhattacharyya2023fabricated; @schwartzman2025unreliable; @mccavitt2026miscites]

### Worked synthetic audit

Suppose an AI draft for a fictional journal club says: “AAOS strongly recommends total hip arthroplasty over every other option for all older patients with displaced femoral neck fractures,” citing a plausible-sounding but incomplete AAOS title. First check the issuing body's actual guideline, not the model's summary. The original 2021 AAOS document distinguishes arthroplasty versus fixation (strong) from total versus hemiarthroplasty (moderate, properly selected patients, possible functional benefit and increased complications). The generated sentence merges two recommendations and loses their qualifiers; mark it unsupported as written, then revise the claim to match the guideline and cite the original. Do not use the example to decide a real patient's treatment. [@aaos2021hipfractures; @icmje2026references]

A numerical study claim needs the same discipline. “AI fabricated 69% of citations” is incomplete without naming Gravel's 2023 ChatGPT-3.5 test, 41 of 59 checked references, and its question/prompt setup. “AI answers were 76.3% accurate” from McCavitt refers to concordance against one AAOS hip-fracture guideline, not clinical diagnosis or patient outcomes. An evidence ledger should carry model/version, date, prompt task, denominator, comparator/reference standard, section/table locator, and exact supported wording. [@gravel2023fake; @mccavitt2026miscites]

### Limits and misconceptions

- A real DOI/PMID or existing article does not prove that the article supports a generated claim. ICMJE requires checking the associated statement, and McCavitt separated bibliographic accuracy from guideline concordance. [@icmje2026references; @mccavitt2026miscites]
- AI self-checking is not independent source review. The clinical reviewer must open the original guideline or paper and assess applicability. [@icmje2026references]
- A clear answer is not a reliable answer: McCavitt found 88.2% excellent clarity while 7.9% of references were fabricated under its definition. [@mccavitt2026miscites]
- An old model's observed failure rate must not be presented as the current rate for all LLMs. The studies' versions and experimental conditions differ. [@gravel2023fake; @bhattacharyya2023fabricated; @mccavitt2026miscites]
- If a citation cannot be fetched or a central claim cannot be verified, record it as UNVERIFIED; do not invent a supporting source. [@icmje2026references]

```keytakeaways
- Audit claims and citations as separate questions.
- Existing paper does not mean supporting paper.
- Check guideline population, wording, and strength.
- Report model, prompt, date, and denominator with rates.
- Clarity and citation fidelity are different endpoints.
- Remove unsupported claims before clinical or research use.
```

### Suggested visuals

1. Claim-to-source audit flow: atomic claim → bibliographic identity → open original → match population/outcome/strength → supported, qualified, unsupported, or unverified → human revision. Cite ICMJE and AAOS; label as a proposed procedure. [@icmje2026references; @aaos2021hipfractures]
2. Study comparison table: Gravel, Bhattacharyya, Schwartzman, and McCavitt with model/version, test date, task, denominator, measured citation outcome, and limitation. Do not plot their percentages on a common axis without the different definitions and samples. [@gravel2023fake; @bhattacharyya2023fabricated; @schwartzman2025unreliable; @mccavitt2026miscites]
3. Guideline qualifier diagram: AAOS displaced femoral-neck fracture recommendations with one branch for arthroplasty versus fixation (strong) and another for total versus hemiarthroplasty in properly selected patients (moderate, complications trade-off). [@aaos2021hipfractures]

## Open questions / UNVERIFIED claims

- An exact patient-data upload approval pathway cannot be specified without the hospital's policy, the particular tool's contract/settings, and the current applicable PDPA subordinate rules. No vendor retention, training, storage, or security guarantee is made here.
- The 2026 ChatGPT-5 AAOS-citation study was visible in PubMed search results, but the full original paper could not be opened through the approved reader. Its numerical findings should not enter the report unless a later researcher or validator opens the original and verifies its methods and results.
- No study in this group evaluates the proposed privacy-before-prompt decision sequence or claim-audit flow as a prospective patient-safety intervention. Present them as operational safeguards, not proven outcome improvements.
