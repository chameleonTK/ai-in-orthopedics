# AI in Existing Productivity and Visual Tools — Research Notes

Web sources accessed **2026-11-08**. Time-sensitive facts carry **(verified Nov 2026)**. Citations are `[@bibkey]`.

<!-- Scope paragraph: audience, depth, what is in/out. -->

# Group A research notes — Level 2 INTEGRATE

Scope: Topics 1–2 of the approved outline. Audience: orthopedic surgeons and other technical readers new to AI in existing productivity tools. Depth: comprehensive. Primary sources accessed **2026-11-08**. All product capabilities and access conditions below are time-sensitive and must carry the report's verification marker. All proposed examples use synthetic, non-patient data. A vendor help page establishes what its product says it can do; it does not establish clinical effectiveness.

## 1. AI in documents and spreadsheets: drafting, summarizing, tabulating, and checking orthopedic work products.

### Definitions and mechanism

**Embedded AI assistance** operates inside the application that holds the editable artifact. It can read the accessible document or workbook context, propose new text, tables, formulas, charts, or edits, and often lets the user accept or reject a suggestion. This differs operationally from copying content to a separate chat because the output can be inserted into the same file and, in some modes, the AI can edit the artifact directly. The exact permissions, context, and insertion behavior vary by product and account. Google lists Gemini in Docs, Sheets, and Slides as features requiring eligible Workspace or Google AI plans; Microsoft similarly says Word and Excel capabilities depend on subscription and organization settings [@google2026geminiworkspace] [@microsoft2026worddraft] [@microsoft2026excelstart]. These claims were checked 2026-11-08.

The generic task loop is (1) select a source document or structured table; (2) state the transformation, intended reader, and constraints; (3) request a draft or analysis; (4) inspect the proposed edits and their provenance; (5) recompute numbers or compare the summary with the source; (6) retain or revise the result. In Google Docs, Gemini can draft and refine content, use specified Drive sources, and show suggestions to accept; Microsoft Word offers drafting, in-place editing, rewriting selected text, transforming content into tables or images, and optional source citations [@google2026docswrite] [@microsoft2026worddraft]. Microsoft explicitly says to verify facts, numbers, citations, names, and policy statements before sharing [@microsoft2026worddraft].

In Microsoft Word, a document-question response may show citations pointing back into the document, but an open-ended question can produce an answer from the model if the answer is absent from the file. Therefore a document citation establishes where the answer appears *within that document*; it does not validate the document's medical or scientific accuracy [@microsoft2026wordchat]. In Google Docs, specifying a source file can improve traceability but still requires checking the suggested wording against that source [@google2026docswrite].

For spreadsheets, a natural-language request has to map field names, table orientation, and intended operation to exact cell references and executable formulas. Google documents table creation, formula generation, analysis, charts, and editing actions in Sheets, with a preview or insertion step for many actions [@google2026geminisheets]. Microsoft documents Copilot creating formulas, tables, PivotTables, charts, and editable workbook changes; its current interface distinguishes editing, plan, and chat-only modes, so a clinician must know whether a prompt merely analyzes or changes the workbook [@microsoft2026excelstart]. These are product descriptions as of 2026-11-08, not comparative tests.

### Practical orthopedic work products and trade-offs

**Document example (synthetic):** give the AI an institution-approved, non-patient protocol excerpt and request a draft resident teaching checklist. Ask it to retain the exact evidence statements and mark any unsupported additions. A human reviewer compares every medication, timing, contraindication, and citation to the approved source before use. The tool's draft and rewrite features support this workflow mechanically [@google2026docswrite] [@microsoft2026worddraft], but the cited product pages do not measure orthopedic teaching or patient outcomes. If the output is a patient-facing handout, Level 2 Topic 3 and Responsible AI add readability, clinical, and privacy checks.

**Spreadsheet example (fully synthetic, administrative):** a rehabilitation-class attendance tracker has `D2=4` sessions attended and `E2=5` sessions scheduled, so `=D2/E2` yields `0.8` or `80%` when formatted as a percentage. This is illustrative arithmetic, not a clinical score or outcome. An AI can suggest the formula, but the reviewer must confirm numerator and denominator, whether missing sessions count, whether duplicates exist, and behavior when `E2=0`. Then independently recompute at least a few rows by hand or with another method. A formula that runs is not necessarily the intended calculation.

Microsoft says Copilot can explain formulas and identify trends and outliers, but explicitly instructs users to review, edit, and verify generated insights [@microsoft2026excelinsights]. Google likewise exposes formula generation and analysis steps, and it permits previewing charts and inspecting analysis steps [@google2026geminisheets]. These features are useful for *candidate* transformations; neither vendor doc proves that a generated analysis is statistically appropriate for a research question.

**Data lineage caveat:** Google says a chart generated by Gemini in Sheets is placed with underlying data in a new tab and is linked to that tab. It specifically says the chart does not respond to subsequent changes in the original data range (except a distinct Connected Sheets/BigQuery path). Thus a clinician who updates the original workbook must check whether the chart is stale or re-create the chart from the current data [@google2026geminisheets]. This is a concrete, time-sensitive product behavior checked 2026-11-08.

### Empirical evidence and limits

Noy and Zhang ran a preregistered online experiment assigning occupational writing tasks to **444 college-educated professionals**, randomly exposing half to ChatGPT. The authors' working-paper abstract reports time taken decreased by **0.8 standard deviations** and evaluator-rated output quality increased by **0.4 standard deviations**; Section 2.2 reports a **10-minute (37%)** reduction relative to a control-group mean of **27 minutes** and a **0.45-standard-deviation** increase in evaluator grades. These are reported estimates under that study's writing-task conditions, not orthopedic-clinic outcomes, and the tested tool was a chatbot rather than a specific embedded Docs or Word feature [@noy2023productivity]. The accessible source was the authors' MIT working paper; the Science publisher page could not be opened (403). Do not transfer these numeric results to clinical quality or current product versions.

Zhao and colleagues formulated natural-language-to-formula generation on spreadsheet tables in *Findings of EACL 2024*. Their benchmark contains **70,799** query–formula pairs over **21,670** tables and **37** formula-function types (abstract). In Table 2 / Section 5.3, their task-specific fCoder achieved **70.6% exact matching** and **77.1% execution-result accuracy**, while the GPT-3.5 10-shot baseline had **21.4% exact matching** and **25.2% execution-result accuracy** on the test set. The authors' table-shift experiment dropped to **6.7% exact matching** after repositioning tables, mainly due to wrong cell indices. This demonstrates that mapping natural language to exact references is nontrivial; it does *not* benchmark present-day Gemini or Copilot [@zhao2024nl2formula]. Their dataset was constructed from other task datasets rather than ordinary clinical workbooks, limiting direct transfer.

Thorne's original spreadsheet-formula experiments report that ChatGPT sometimes produced correct formulas and reasoning but broke down with sparse, uncertain, or complex information. The preprint abstract does not give a generalizable error rate; use it for the specific failure mechanism, not an overall accuracy claim [@thorne2023spreadsheet]. A product offering formula generation is therefore distinct from evidence that it generates a correct formula for a particular clinical or research workbook.

### Misconceptions and verification steps

- **"A citation in the side panel validates the clinical claim."** A citation to a source file identifies provenance; the reviewer still checks that the cited passage supports the claim and that the source itself is authoritative [@microsoft2026wordchat].
- **"A working formula is the right formula."** Execution success does not establish denominator, missing-data, unit, subgroup, or cell-range correctness; the NL2Formula evidence shows how cell reference placement creates errors [@zhao2024nl2formula].
- **"A refreshed source automatically refreshes every chart."** Google explicitly documents a generated-chart case where the original-range update does not propagate [@google2026geminisheets].
- **"AI writing productivity data proves orthopedic patient benefit."** Noy and Zhang measured generic professional writing; no patient outcome was evaluated [@noy2023productivity].

The applied verification protocol is to keep an original copy, record the input source and prompt, review an edit diff, check citations/quantities against source, recompute representative rows and edge cases, and obtain a clinician's approval for anything interpreted as clinical guidance. This is a proposed workflow synthesized from the tool mechanisms and their stated need for review [@microsoft2026worddraft] [@microsoft2026excelinsights]; it is not a measured intervention.

### Suggested visuals

1. **Source-to-artifact pipeline:** a conceptual flow with source protocol or workbook → AI suggestion → human comparison → corrected artifact → approved distribution. No quantitative axes. Draw from the Google and Microsoft product workflows and explicit review instructions [@google2026docswrite] [@microsoft2026worddraft] [@google2026geminisheets].
2. **Task and failure-mode table:** rows for document summary, draft checklist, formula, chart, and spreadsheet insight; columns for source context, AI action, human check, failure mode. All cells supported by the cited product docs and NL2Formula findings [@microsoft2026wordchat] [@google2026geminisheets] [@zhao2024nl2formula].
3. **Synthetic cell-lineage diagram:** original attendance cells D2/E2 → generated chart's new data tab → chart; highlight that original-range changes may not update the chart [@google2026geminisheets]. Label the attendance values illustrative.

```keytakeaways
- Embedded AI can draft or edit an artifact; clinicians still own the released content.
- Source citations identify passages, not the truth of a medical claim.
- Verify every spreadsheet formula's cells, units, denominator, and edge cases.
- A generated chart can become stale when its original data changes.
- Generic writing gains do not establish clinical benefit.
```

## 2. AI in slides and presentation workflows for teaching and conferences.

### Definitions and production mechanism

An **AI-assisted presentation** may contain model-drafted text, generated slide layouts, source-derived summaries, charts assembled from supplied data, or illustrative images. A **data-grounded chart** is a visual encoding of a specified dataset; a **decorative visual** supports communication but makes no measured claim. A clinical figure or chart carrying evidence must retain a traceable source and faithful labels, units, and denominators. The ICMJE illustration guidance is written for medical manuscripts, not slide decks; its instructions on high-resolution diagnostic images, clear labels and symbols, legends, and source permissions are relevant considerations for adapting scientific figures into teaching or conference slides [@icmje2026manuscript].

For a teaching deck, first define the audience and learning objective; then supply an approved source or outline; ask AI for a slide outline; inspect the sequence and every clinical statement; insert validated visuals; add citations and explanatory notes; check display legibility and accessibility. For a research or conference deck, the same loop requires checking numerical claims and chart links against the study tables or datasets. This is a recommended workflow synthesized from capabilities and review requirements, not a tested clinical protocol.

Google's current Slides help describes generating new slides, images, summaries, and text, including using Drive files as references. It says an eligible Workspace or Google AI plan is required and warns users not to rely on generated suggestions as medical or other professional advice [@google2026geminislides]. Google separately describes image and slide-image generation and explicitly distinguishes an image-of-a-slide from an editable generated slide; the image-of-a-slide feature is beta and may make mistakes [@google2026slidesimages]. These details were checked 2026-11-08 and may change.

Microsoft's October 2026 PowerPoint help describes creating a presentation from a prompt or Word document, optionally using organizational brand assets, and advises structured Word styles for source organization [@microsoft2026powerpointcreate]. Microsoft also explicitly asks users to review and edit the generated deck and verify facts [@microsoft2026powerpointprepare]. Whether a named feature is present depends on subscription, app version, and organizational settings; a product example is not a promise of availability for every hospital.

Canva says its AI presentation workflow can take a CSV, Canva Sheet, or connected source and produce charts, headlines, and a narrative that the user can edit. It states that a later prompt does **not** automatically change charts already generated [@canva2026datapresentation]. Canva's chart help says that without supplied data it generates **sample data** from the prompt, and even with user-provided data results should be checked; its chart data does **not** sync automatically with the source and must be refreshed or re-uploaded [@canva2026aicharts]. These facts were checked 2026-11-08. A visually persuasive chart may therefore be an illustration or a snapshot, not a current research result.

### Worked example: teaching versus conference presentation

**Teaching example (synthetic):** a resident lecture on a fracture-management concept uses an institution-approved source. The AI proposes slide headings and speaker notes. The surgeon checks the source paragraph for each management claim, verifies any visual anatomy and orientation, then labels each figure as an illustration or an actual clinical/radiographic example. The source content must be reviewed for currency and local applicability before release. The product capabilities allow this generation workflow [@google2026geminislides] [@microsoft2026powerpointcreate], but these sources do not establish better learning outcomes.

**Conference example (synthetic administrative data):** a slide shows attendance of a rehabilitation class, with four attendees out of five scheduled for one session. The chart title must say what was counted, whether the denominator is scheduled people or sessions, and the observation date. An AI-created bar chart cannot supply a missing denominator or justify a clinical conclusion; the presenter checks the source table and the chart's underlying data tab. If using Canva chart generation without uploading the source, the chart would contain generated sample values and must be labeled illustrative or replaced with actual data [@canva2026aicharts]. This example intentionally avoids real patient records and clinical efficacy claims.

### Empirical evidence and limits

The cited Google, Microsoft, and Canva documents establish feature behavior, not effectiveness in orthopedic teaching, consent, or conferences. No primary controlled study was identified in this group that isolates *embedded presentation AI* and measures orthopedic learning outcomes or patient outcomes. The generic professional-writing experiment of Noy and Zhang [@noy2023productivity] cannot fill that gap because it tested a different task and tool. The report should state this evidence gap plainly rather than attach a numerical benefit to slide generation.

The ICMJE manuscript recommendations supply a primary professional standard for scientific figure handling: figure letters, numbers, and symbols should remain legible after reduction; legends explain images; published material needs attribution and sometimes permission; and diagnostic images should be high resolution [@icmje2026manuscript]. Treat these as manuscript recommendations used by analogy for a conference deck, not as an institution's presentation policy.

For accessibility, Microsoft recommends PowerPoint's Accessibility Checker, unique slide titles, logical reading order, sufficient contrast, alt text for meaningful visuals, and not conveying information only through color [@microsoft2026powerpointaccess]. These are concrete design checks. A generated image or chart may be aesthetically polished while lacking a meaningful alt-text description, a readable legend, or traceable data. For slides used in a projector setting, inspect them at actual display size as a practical quality-control step; this is an editorial recommendation, not a measured outcome.

### Misconceptions and release checks

- **"A polished AI slide is already an evidence slide."** Verify each claim, the dataset and measurement behind charts, the source and permissions for diagnostic images, and the caption's meaning [@icmje2026manuscript].
- **"A generated chart uses my data."** Canva says it may use sample data if none were provided [@canva2026aicharts].
- **"A chart updates when the source file changes."** Google Sheets and Canva document cases where generated charts are not linked to original-source updates [@google2026geminisheets] [@canva2026aicharts].
- **"An AI-generated slide is always editable."** Google's image-of-a-slide pathway differs from an editable slide feature [@google2026slidesimages].
- **"Slide accessibility comes for free from a template."** Alt text, reading order, contrast, and titles still require checking [@microsoft2026powerpointaccess].

For every chart, write down the data source, extraction date, variable definition, numerator, denominator, unit, subgroup, and aggregation. Compare the plotted values against the actual dataset or study table; then check axis labels and footnotes. For every clinical image, confirm source, permission, orientation, labels, and whether it is illustrative or diagnostic. For every AI-generated sentence, compare with the cited guideline or study. These are proposed verification steps grounded in the observed failure modes and professional guidance [@canva2026aicharts] [@icmje2026manuscript].

### Suggested visuals

1. **Slide-production swimlane:** source author/clinician, AI tool, reviewer, final presenter. Show checkpoints for outline, claim verification, visual verification, citation, and release [@microsoft2026powerpointprepare] [@google2026geminislides] [@icmje2026manuscript].
2. **Chart provenance table:** columns for tool, input data, generated chart data, update linkage, and required check. Google Sheets' new-tab behavior and Canva's sample-data/non-sync behavior supply the tool-specific rows [@google2026geminisheets] [@canva2026aicharts].
3. **Scientific slide checklist figure:** qualitative checks for title, source, chart axes, denominator, caption, orientation, contrast, reading order, and alt text [@icmje2026manuscript] [@microsoft2026powerpointaccess].

```keytakeaways
- AI can assemble slides; evidence claims still need source-by-source review.
- A chart without supplied data may contain generated sample values.
- Generated charts may not track later changes in source data.
- Distinguish an illustrative image from an evidence-bearing clinical figure.
- Check slide titles, contrast, reading order, alt text, and legibility.
```

# Level 2 INTEGRATE — Group B research notes

Access date for current product and policy claims: **2026-11-08**. These notes cover outline topics 3–5. Product documentation describes functionality or terms; it is not evidence that a patient benefits from a generated handout. All examples below are synthetic and contain no patient information.

## 3. Canva and similar visual tools for patient education, rehabilitation timelines, posters, and illustrations.

### Definition, mechanism, and appropriate scope

A **patient education visual** is an artifact intended to explain a clinical concept or a prescribed pathway to a patient or caregiver. A poster may instead address public information, a clinic process, or conference communication. A **rehabilitation timeline** is especially sensitive: a time point, restriction, red flag, or exercise is a clinical instruction, even when presented in a pleasing graphic. The visual editor handles layout, typography, icons, and export; it does not establish the correctness of those instructions. A generated decorative image can support visual hierarchy but should not be allowed to depict a clinically specific anatomical or implant configuration without expert checking.

Canva's current Magic Design help (accessed 2026-11-08) describes a workflow of entering a short description, optionally adding files/brand context, generating a design, and then editing it. It can arrange and stylize user material and incorporate stock or generated media. This establishes a convenient **design** workflow, not a clinical-content validation workflow [@canva2026magicdesign]. Canva's AI terms explicitly assign responsibility for input and output to the user, say that accuracy is not verified by Canva, and prohibit tailored medical advice without qualified professional involvement. The terms also distinguish ownership of a generated whole from licenses over incorporated Canva library content; outputs may not be unique [@canva2026aiterms]. Its content license differentiates Free, Pro, Branded, and Education content, with more restrictive categories controlling a mixed design. A department planning external distribution should check the actual asset license, including whether a Pro item is being separated from its design [@canva2026contentlicense]. These are current terms as of 2026-11-08, not a legal interpretation of a particular hospital's contract.

Recommended reproducible sequence: (1) choose the intended reader and clinical purpose; (2) obtain a dated, locally approved source protocol and freeze its version; (3) extract only supported statements into an instruction ledger with source section, patient subgroup, effective date, and owner; (4) specify the diagram's structure and provide only synthetic or authorized inputs; (5) generate or lay out a draft; (6) compare every displayed instruction, date, arrow, icon, and omission with the ledger; (7) have the responsible orthopedic surgeon or therapist approve the clinical content and a suitable reader check clarity; (8) export, inspect the actual PDF/print size, and record the version. For brand or graphic production, the design tool is useful; for clinical recommendations, the approved protocol remains the authority. Canva access to AI features depends on plan and administrator settings; its help says owners/admins of supported team, business, enterprise, and education plans can configure access (accessed 2026-11-08) [@canva2026adminai].

### Evidence on content, readability, and supervision

The closest original orthopedic evidence concerns **text** patient education, not Canva or AI timelines. Nassar et al. simplified 806 English and Spanish orthopedic patient education documents with standardized ChatGPT-4o prompts in March 2025. Two blinded clinicians compared a fidelity subset of 86 documents, for which human easy-to-read versions existed, against the originals for hallucinations, omissions, and inconsistencies. The PubMed abstract reports English mean reading grade 8.6 in originals versus 6.1 after AI simplification and Spanish 5.8 versus 3.5. It reports fewer English omissions and fewer inconsistencies with ChatGPT-4o than human simplification, but **higher Spanish hallucinations**; GPT-5 assessment was an **unblinded post hoc** analysis. The abstract provides no rates for these error categories, so the writer should not invent a percentage. Readability and fidelity are separate outcomes [@nassar2026fidelity, abstract Methods and Results]. This study supports review of simplified wording; it does not show improved comprehension, adherence, or recovery from a designed visual.

Yang, Lin, and Zhang's preliminary 2025 knee osteoarthritis study randomly allocated 60 newly diagnosed participants to physician education (18), free ChatGPT education (21), or supervised ChatGPT education using a predefined five-question outline (21). The research team checked AI answers, and an independent blinded physician assessed patient knowledge on a 0–100 visual analogue scale. **Table 2** reports mean knowledge 95.6 ± 5.3 for physician education, 82.1 ± 12.3 for free AI education, and 95.3 ± 4.7 for outlined AI education; supervised versus physician P=0.879 and free versus physician P<0.001. The outlined group asked 10.3 ± 7.6 questions versus 17.0 ± 9.3 in the free group (P<0.001), so more interaction did not equate to more measured knowledge. This is a small, condition-specific, text-chat study, not proof of equivalence or of a visual design benefit [@yang2025koa] (Methods; Table 2).

Caterson et al. generated letters and management plans from 15 synthetic orthopedic scenarios using GPT-3 and ChatGPT; three orthopedic clinicians scored accuracy. ChatGPT letters averaged 8.7/10 versus GPT-3's 7.3/10 (P=0.024), while the authors still observed inappropriate omissions and insertions. The direct lesson for a handout is to inspect content against the input and source, not infer safety from grammatical fluency. The benchmark used older models and synthetic scenarios [@caterson2024practice, abstract Design and Results]. Nassar's better readability with occasional fidelity faults and Yang's better outcome with an outline are not contradictory: the studies measure different tasks, languages, endpoints, and supervision conditions.

### Worked synthetic timeline and validation matrix

Do **not** prescribe a generic postoperative schedule. Imagine a local team has an approved protocol `ORTHO-REHAB-X`, version `2026-09`, for one defined operation and patient pathway. Before opening the design tool, the team extracts an illustrative ledger:

| Timeline field | Source record required | Draft visual check | Release decision |
|---|---|---|---|
| Phase title and date range | Exact protocol section and version | Range is copied exactly; no extra weeks inferred | Surgeon/therapist signs off |
| Weight bearing or brace status | Explicit instruction plus subgroup/exceptions | Icon and text agree; left/right and units checked | Clinical owner signs off |
| Exercise milestone | Exact approved list and permitted start condition | No generated exercise added; image depicts allowed motion | Therapist signs off |
| Red flags and contact route | Current local emergency/clinic instruction | Prominent and readable at final print size | Service owner verifies contact |
| Follow-up and change control | Clinic appointment process, not guessed date | Version/date and “follow your own care team's plan” placement checked | Final release logged |

This is a **structure example only**: the table intentionally contains no actual postoperative instructions. A prompt may request a three-column design with phase, activities, and warning area while telling the tool to use provided approved text verbatim. A clinician then compares the rendered PDF line-by-line to the ledger, including what an icon might imply. If the protocol does not specify a date, write “confirm with your care team”; do not let an attractive timeline fabricate one. Human review is operationally justified by the observed omissions/hallucinations in orthopedic PEM studies [@nassar2026fidelity; @caterson2024practice] and the vendor's output disclaimer [@canva2026aiterms].

### Trade-offs and misconceptions

Template reuse can improve consistency and speed; its main risk is that copied content becomes stale while the graphic looks authoritative. AI may simplify text but can drop a contraindication or mistranslate an exception. A readability score is a screening measurement of wording, not a measure of a particular patient's comprehension or a validated recovery outcome [@nassar2026fidelity]. A generated illustration may be decorative while still being *interpreted* by a patient as an instruction; label it, or use a verified schematic when anatomy matters. Licensed artwork and clinically acceptable advice are separate checks [@canva2026aiterms; @canva2026contentlicense].

```keytakeaways
- Use the tool to format an approved instruction ledger.
- Treat every timeline phase, icon, and arrow as a claim to verify.
- Check readability and fidelity separately, in each language.
- Supervised, outlined education performed better than free chat in one small KOA study.
- Inspect license, access controls, and final PDF before release.
```

**Suggested visuals:** (1) Original schematic “protocol → instruction ledger → visual draft → two clinical checks → released PDF,” with cited justification from Canva's Magic Design process and the two orthopedic education studies [@canva2026magicdesign; @nassar2026fidelity; @yang2025koa]. (2) A blank, clearly synthetic rehabilitation-timeline validation matrix derived from the table above, with no clinical schedule. (3) Evidence table comparing Nassar's readability/fidelity endpoints with Yang's knowledge endpoint; keep sample sizes, languages, intervention, and absence of visual testing visible [@nassar2026fidelity; @yang2025koa].

## 4. Scientific figures versus decorative images: anatomy, orientation, labels, implants, and misleading generated details.

### Figure taxonomy and checking mechanism

A **decorative image** communicates mood or visual context; it carries no claimed anatomical, diagnostic, or quantitative truth. A **schematic/teaching illustration** asserts selected relationships and must match a qualified reference. A **clinical image** (radiograph, CT, photograph) is a record of an actual case and needs provenance, orientation, privacy/consent checks, and appropriate interpretation. A **research figure** is a data display: plotted points, segmentation, measured angles, or a graphical abstract must map to an underlying dataset or stated protocol. These categories are operational because readers often assume an image adjacent to a scientific claim is evidence. ICMJE requires clear, legible symbols and explanatory legends for figures and expects appropriate permissions for previously published material [@icmje2026manuscript]. The Office of Research Integrity's hosted image-processing guidance treats scientific digital images as data and instructs researchers to retain originals while processing copies; it is research-integrity guidance, not a current universal legal standard [@ori2008imageguidelines].

For a generated orthopedic figure, verify in this order: (1) state the figure's claim and whether it is merely decorative; (2) identify the source of each structure, measurement, orientation, and label; (3) compare laterality and view (AP/lateral/axial, coronal/sagittal) with a trusted reference; (4) count bones, joints, screws, plate holes, and implants when relevant; (5) check that arrows and legends point to the correct objects and that overlay does not conceal data; (6) compare plotted values, axes, units, denominators, and uncertainty intervals with raw table/calculation; (7) retain source image/data, prompts/edit record, permissions, and version; (8) obtain domain review before publishing or teaching. “It looks plausible” is not a verification method. ICMJE makes human authors responsible for accuracy and originality and asks for disclosure of AI-assisted production [@icmje2026aiauthors].

### Original evidence, with exact units of analysis

Ajmera et al. asked ChatGPT-4 for four prompt variants each of six joints—shoulder, elbow, wrist, hip, knee, ankle—yielding **24** coronal illustrations with annotations. Four panelists used five-point ratings for anatomical correctness, annotations, aesthetics, research-paper usability, and cost-effectiveness. The PubMed **abstract Methods and Results** report that anatomical design varied from poor to good, **all 24** figures scored below average for annotation, the majority of annotations were poor, and **all 24** were below average for research-paper usability; inter-rater ICC was **0.61**. The abstract does not supply individual joint-level scores. This is a direct musculoskeletal test, but of one model/workflow and a small image set [@ajmera2024images].

Strugała et al. tested **six** generators, explicitly including Canva, with a standardized anatomy prompt for **12** anatomical structures and **two** images per structure per model: **144 images**. Four reviewers scored whether reference-listed structures were present and physiologically correct, using Terminologia Anatomica. The PubMed **abstract Methods and Results** report DALL-E as the highest model for present structure-level entries, **56.7%** (95% CI 53.8–59.5), and for correct entries among present structures, **66.0%** (95% CI 62.2–69.5). Combining presence and correctness, the highest **structure-level** fully correct proportion was **37.4% for DALL-E**. This is **not** a Canva score or a proportion of entirely correct images. The abstract reports especially low performance on complex lumbar plexus and celiac trunk regions and does not give model-by-model results for femur, scapula, humerus, or sacrum. The study strengthens the need for structure-by-structure review, but its mixed anatomical tasks should not be treated as an orthopedic-only benchmark [@strugala2026illustrations].

Eldesoqui et al. compared Bing, DeepAI, Freepik, and Gemini on prompts for heart, brain, skeletal thorax, and hand bones on 6 February 2025; two anatomists and a radiologist assessed the results. Their **publisher abstract** reports only Gemini gave a satisfactory hand-skeleton depiction and that other generators had inaccuracies; it also notes erroneous rib count and sternum depiction in several outputs. This is a smaller, different generator/task set, so its seemingly better hand result does not overturn Ajmera's joint and Strugała's structure-level findings [@eldesoqui2025anatomy]. Across the three studies, evaluation criteria and denominators differ: rated images versus structure-level entries versus qualitative expert judgments. Do not pool them into a single accuracy statistic.

The publisher Frontiers reported a **non-orthopedic** 2024 retraction of a paper on spermatogonial stem cells after community concern about AI-generated figures. Its statement says a reviewer had raised valid figure concerns and requested revisions that authors did not address. This is a documented editorial failure example, not evidence of any particular orthopedic image error rate [@frontiers2024statement].

### Worked verification of a synthetic figure

Suppose a conference schematic is captioned “left knee arthroplasty construct, AP view.” A visually polished generated picture shows an unlabeled patella on the side, two femoral components, and a mirrored L marker. The test is not “does it resemble a knee?” The figure reviewer (a) locates the approved reference or original case image, (b) verifies view and left/right marker, (c) checks each implant component and relevant bone relation against operative facts or approved schematic, (d) checks arrows/labels against actual structures, and (e) replaces the generated anatomy or reclassifies it as explicitly decorative if the claims cannot be verified. If an underlying radiograph is used, keep the original and edit a copy; never let a generator reconstruct missing pixels or implant edges as if they were observed [@ori2008imageguidelines; @icmje2026manuscript; @ajmera2024images]. This is a hypothetical error-detection exercise, not a real patient or reported study case.

### Trade-offs and misconceptions

Rapid generation is attractive for early concept sketching and background imagery. Its risk rises when a diagram is used to teach anatomy, demonstrate a technique, or support a measured result. A generated image can have correct high-level shape while incorrect labels or counts; Ajmera's annotation results illustrate that distinction [@ajmera2024images]. A figure legend does not fix incorrect pixels. A provenance note or AI disclosure does not certify anatomical accuracy; it makes responsibility and workflow visible [@icmje2026aiauthors]. ICMJE guidance applies to journal manuscripts; local teaching and patient materials need their own approval owner. A publisher's retraction is a process warning, not a universal ban on every decorative image [@frontiers2024statement].

```keytakeaways
- Classify each image by the claim it makes.
- Verify orientation, labels, anatomy, and implant details against qualified sources.
- Keep raw clinical and research images; edit copies.
- Quote anatomy studies with their exact image or structure denominator.
- Disclose AI assistance where the publication venue requires it.
```

**Suggested visuals:** (1) Original figure taxonomy with rows “decorative / teaching schematic / clinical record / research data display” and columns “required source, review, provenance” based on ICMJE and ORI [@icmje2026manuscript; @ori2008imageguidelines]. (2) Redrawn **data table**, not copied image, with the three original studies' sample sizes, unit of analysis, main failure, and limitation [@ajmera2024images; @strugala2026illustrations; @eldesoqui2025anatomy]. (3) A synthetic joint-label audit diagram drawn from simple shapes without clinically specific claims, displaying check targets (laterality, view, label, component count), clearly marked “illustrative checklist.”

## 5. Review and approval workflow for AI-assisted documents, tables, and visuals before sharing.

### Definition and roles

**Review** is a documented comparison of an artifact's claims and presentation with trusted source records and the intended audience. **Approval** is a named human decision to release a specific version for a specific channel. Tool-generated output is a draft until those steps are complete. Assign an artifact owner before prompting; separate content author/editor, clinical verifier, numerical verifier, visual/accessibility reviewer, and release approver as appropriate to a team's size. A single person may perform several roles, but the record should say who checked what. This is a recommended workflow derived from ICMJE's human-accountability and disclosure requirements for submitted work [@icmje2026aiauthors] and demonstrated errors in orthopedic letters and PEMs [@caterson2024practice; @nassar2026fidelity]. It is **not** a claim that every hospital currently requires this exact sequence.

### Release workflow, step by step

1. **Plan:** Specify artifact type (internal draft, patient handout, conference slide, research figure), audience/language, owner, permitted tool/account, approved data class, source set, and acceptance criteria. For patient material, the clinical protocol and local contacts are the source; for research, raw data and manuscript methods are the source.
2. **Generate with controlled input:** Use synthetic examples for demonstrations. Record tool, feature, date, input version, and what was AI-assisted. Before use of real information, verify the institution's rules and the particular account/service contract. Vendor claims differ by service and account: Canva's current AI terms say some inputs may go to technology partners and privacy settings govern improvement use [@canva2026aiterms; @canva2026privacysettings]; Google describes Workspace files as restricted by default and says private file content is not used to train foundation models, while its Gemini help notes that optional sharing with other consumer services may be processed under different terms [@google2026workspaceprivacy; @google2026geminiprivacy]; Microsoft's documentation says commercial Copilot uses permitted Microsoft Graph content and does not use prompts, responses, or Graph data for foundation-model training [@microsoft2026copilotprivacy]. These are **vendor statements accessed 2026-11-08**, not evidence of local institutional authorization or a substitute for confidentiality review.
3. **Content trace:** For each clinical instruction, number, quote, reference, and visual label, record the specific underlying document, table/cell, protocol clause, or image/data file. Reopen references rather than accepting a generated bibliography. Nassar et al. found language-specific hallucination differences, so translated versions need independent review [@nassar2026fidelity].
4. **Independent arithmetic and figure check:** Recompute table totals, percentages, denominators, units, chart scales, and confidence intervals from source cells. Canva's AI chart help says it can produce sample data when no data are supplied, so an attractive chart is not evidence of actual clinic measurements [@canva2026aicharts]. For scientific images, use the anatomy/provenance checks in topic 4 [@ajmera2024images; @icmje2026manuscript].
5. **Audience and presentation check:** Read the exported artifact at actual size; inspect language, risk/exception visibility, contrast, reading order, alt text or descriptive caption, and whether a translated copy matches the clinical source. Microsoft's PowerPoint accessibility guidance identifies slide titles, reading order, and alternative text as practical checks; use equivalent checks in the final medium [@microsoft2026powerpointaccess].
6. **Rights and disclosure:** Check asset licenses, reuse permissions, patient image rights/consent where relevant, and venue-specific AI disclosure. ICMJE says human authors remain accountable and AI-generated material is not an acceptable primary source; for journal submissions, describe the AI use in the cover letter and work as applicable [@icmje2026aiauthors; @canva2026contentlicense].
7. **Release and change control:** Resolve or explicitly quarantine all critical discrepancies; approval applies to a dated file hash/version and audience. If a protocol, product feature, or source paper changes, re-review affected claims. Canva's feature/permission controls and AI limits can change, so tool instructions should be checked when the workflow is run [@canva2026adminai; @canva2026aiterms].

### Applied acceptance criteria by artifact

| Artifact | Minimum evidence gate | Reviewer | Stop-release example |
|---|---|---|---|
| Internal synthetic draft | Inputs identified; unverified claims tagged | Author or task owner | Fabricated source silently presented as real |
| Patient handout/timeline | All instructions and risks linked to approved protocol; language and local contacts checked | Responsible clinician plus suitable patient-education reviewer | Missing exception, incorrect restriction, unapproved translation |
| Teaching/conference slides | Claims/citations checked; plots recomputed; image status declared | Presenter and domain expert for clinical figures | Decorative anatomy presented as diagnostic evidence |
| Research manuscript figure/table | Raw data/original image retained; transformations documented; permissions and venue policy checked | Authors, statistician/image specialist as needed | Generated measurements without underlying data |

The examples are proposed **acceptance criteria** for the report, not a claimed external standard. ICMJE directly governs authorship and submission practices in its scope [@icmje2026aiauthors; @icmje2026manuscript]. ORI's hosted image-processing guidance supports retaining raw scientific images [@ori2008imageguidelines]. A local institution may require additional steps, approvers, or specific systems.

### Worked trace and disagreements

For a hypothetical slide claiming “46 of 60 patients returned at six weeks, 76.7%,” the reviewer should locate the underlying synthetic register, confirm the eligible denominator and follow-up definition, independently calculate `46 / 60 × 100 = 76.666…%`, round under the stated rule, and verify the plot/label uses the same denominator. If the register instead contains 60 enrolled but only 54 eligible for follow-up, the percentage and claim change; do not approve until resolved. The calculation is a synthetic arithmetic illustration, **not** an observed study finding. The point is to make every number reproducible from source data. For generated handout wording, compare a simplified instruction to its original clause and check omissions, exactly the failure categories that blinded clinicians evaluated in Nassar et al. [@nassar2026fidelity]. For research pictures, compare the final figure with the preserved original as ORI recommends [@ori2008imageguidelines].

The product privacy statements above may appear to disagree; they describe different services and account conditions. Record the actual account, configuration, contract, and data class rather than importing a blanket claim from a vendor help page. Likewise, Nassar's simplified text often retained acceptable fidelity while Caterson's model-generated letters included occasional incorrect additions: both support task-specific checking, because the input, model generation, and outcome differ [@nassar2026fidelity; @caterson2024practice].

### Misconceptions and limits

“Human in the loop” is not meaningful unless the person has the source, expertise, time, and authority to reject the artifact. A citation-looking string is not a verified reference; AI disclosure is not an accuracy check [@icmje2026aiauthors]. A vendor promise about foundation-model training does not establish that identifiable patient data can be uploaded under local rules [@google2026geminiprivacy; @microsoft2026copilotprivacy]. An internal draft can have lighter presentation review, but it must remain visibly draft when clinical claims are unresolved. No universal institution-wide approval chain was found in the cited primary guidance; the report should present this as a template to adapt locally.

```keytakeaways
- Name the owner, audience, source, and release criteria before generation.
- Trace every clinical claim and number to a specific record.
- Check final exported text, chart, and image at use size.
- Apply account-specific privacy, license, and venue rules.
- Release a dated version only after a named human approval.
```

**Suggested visuals:** (1) Original swimlane: author/source owner → AI draft → content and numerical reviewers → clinical approver → release log, citing ICMJE human responsibility and the orthopedic error studies [@icmje2026aiauthors; @nassar2026fidelity; @caterson2024practice]. (2) The artifact-by-gate table above, labeled as a proposed local workflow, not a validated regulation. (3) A traceability card for one synthetic percentage showing numerator, denominator, formula, plotted label, reviewer, and version. (4) Vendor data-handling comparison restricted to exact account categories and statements on the accessed pages; include “local authorization: check institution” [@canva2026aiterms; @google2026geminiprivacy; @microsoft2026copilotprivacy].

## Open questions / UNVERIFIED claims

### Group a
- No controlled orthopedic study was located here that isolates Gemini Slides, PowerPoint Copilot, or Canva AI presentation use and measures learning or patient outcomes. Do not claim such a benefit.
- The report's Noy and Zhang estimates are from their 10 March 2023 MIT working paper (444 participants; 37\% time reduction; 0.45 SD quality increase). The later published *Science* abstract lists 453 participants, 40\% time reduction, and 18\% quality increase [PubMed PMID 37440646]. The bibliography now cites the working paper directly so the reported numbers and source version match. The Science publisher DOI page returned 403, but PubMed confirms its published metadata.
- Product access, plan names, availability by region/language, and interface labels are time-sensitive. The official Google, Microsoft, and Canva pages cited in the report were re-opened on 2026-11-08. Recheck them again at actual deployment or later publication.
- Institutional rules for uploading internal documents or clinical data are unknown; defer to the Responsible AI report and local governance, and do not infer permission from vendor product documentation.

### Group b
- **UNVERIFIED source access:** Travis et al., *Evaluation of ChatGPT-4o as a Patient Information Tool for Common Orthopaedic Surgeries* (2025; DOI 10.5435/JAAOSGlobal-D-25-00341) is named in the approved outline. Search snippets were available, but the direct PubMed page rendered blank and the publisher page could not be opened. Do not cite its numerical results until a primary page is accessible. The Nassar and Yang studies supply verified text-education evidence instead.
- **Evidence gap:** No directly opened controlled study in this research group establishes that Canva-generated orthopedic rehabilitation timelines improve patient comprehension, adherence, or clinical outcomes. Do not transform design capability or a text-chat study into that claim.
- **Institutional rules:** The specific hospital's approved AI tools, data classes, patient-image permissions, release approvers, and country-specific legal obligations were not supplied. Do not state them as established facts. The workflow is a suggested template for local adoption.
- **Product drift:** Magic Design capabilities, feature entitlements, admin controls, AI terms, privacy statements, and license wording were read on 2026-11-08 and should be rechecked for a later publication or actual deployment.
- **Study granularity:** Ajmera's and Strugała's accessible abstracts do not provide every joint/model's detailed score. Do not invent Canva-specific anatomical accuracy, an image-level 37.4% accuracy, or pooled accuracy across the three illustration studies.

## Practical-tool addendum (2026-11-08)

The plan explicitly names Google Docs, Sheets, Slides, and Canva. The report now places their tasks in one early table and walks through a **synthetic** four-artifact knee-arthroplasty rehabilitation teaching workflow. The documented product actions were checked against [Gemini in Docs](https://support.google.com/docs/answer/13447609?hl=en) [@google2026docswrite], [Gemini in Sheets](https://support.google.com/docs/answer/14356410?hl=en) [@google2026geminisheets], [Gemini in Slides](https://support.google.com/docs/answer/14355071?hl=en) [@google2026geminislides], and [Canva Magic Design](https://www.canva.com/help/use-magic-design/) [@canva2026magicdesign]. The fictional attendance calculation is 4/5 = 80%; it is administrative arithmetic, not a clinical outcome. The workflow does not assert automatic transfer between products, actual institutional access, or a validated patient handout. The reviewer checks each artifact against its source and actual output type.
