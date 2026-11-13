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

## Open questions / UNVERIFIED claims

- No controlled orthopedic study was located here that isolates Gemini Slides, PowerPoint Copilot, or Canva AI presentation use and measures learning or patient outcomes. Do not claim such a benefit.
- The Science publisher DOI page for Noy and Zhang returned 403. The authors' accessible MIT working-paper version was opened and used for the numerical findings; validator should recheck bibliographic metadata and, if possible, the published version.
- Product access, plan names, availability by region/language, and interface labels are time-sensitive. The official pages were accessed on 2026-11-08; the validator must re-fetch them before finalizing the report.
- Institutional rules for uploading internal documents or clinical data are unknown; defer to the Responsible AI report and local governance, and do not infer permission from vendor product documentation.
