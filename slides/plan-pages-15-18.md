# Presentation redesign plan — Pages 15–18

Scope: replace the four INTEGRATE content pages in `slides/main.tex`. Page numbers refer to the current 78-page deck, not the historical teaching-page numbers in `presentation.md`. This file is a plan; slide implementation is pending.

Teaching sequence: **What the tools can do → What can go wrong → What scientific visuals require → What published failures show.**

Keep the current INTEGRATE divider on page 13, tool gallery on page 14, RESEARCH divider on page 19, existing palette, typography, and active Level 2 tracker. Page 14 introduces tool identities; page 15 explains their practical functions. Reuse the existing seven tool-logo assets. Product functions below summarize the Level 2 report's dated descriptions rather than claiming identical capabilities across products or availability in every account.

## Page 15

- **Page title:** AI works inside the tools you already use

- **Objective of this page:** Show the practical value of integrated AI across four familiar types of work product.

- **Content Outline:**
  - **Google Docs / MS Word:** Draft, summarize, rewrite, and organize supplied text. Example artifact: a resident checklist or patient FAQ based on an approved source.
  - **Google Sheets / MS Excel:** Suggest formulas, summarize tables, and create charts. Example artifact: a synthetic administrative attendance summary.
  - **Google Slides / MS PowerPoint:** Draft presentations, organize content, and revise slide text. Example artifact: a teaching or conference deck based on supplied material.
  - **Canva:** Turn supplied text into editable designs and visual layouts. Example artifact: a patient infographic, rehabilitation timeline, or teaching poster.
  - Bottom message: **AI helps produce the artifact; a person verifies its content.**

- **Visual / Layout Suggestion:** Four equal-width columns in the requested order. Each has a short category heading, the relevant existing tool icons, two or three concise feature lines, and one small example-artifact label at the bottom. Align icon areas and feature blocks across columns. Use a single shared takeaway strip below the columns. Keep detailed examples and feature conditions in presenter notes so the slide remains readable.

- **Short script for presenter:** “Level 2 brings AI into the files we already work with. It can help draft text, suggest formulas, build presentations, and arrange visual material. The practical benefit is a draft we can edit and inspect.”

- **Source:** [Level 2 report](../02-integrate/report/main.pdf), “AI in documents and spreadsheets,” “AI in slides and presentation workflows,” and “Canva and similar visual tools.” TeX entry point: [main.tex](../02-integrate/report/main.tex); detailed content: `_p1.tex`, `_p2.tex`, and `_p3.tex`.

## Page 16

- **Page title:** AI inside familiar software still produces a draft artifact

- **Objective of this page:** Make three concrete failure modes memorable and connect each to a practical check.

- **Content Outline:**
  - **Wrong cells:** A generated formula or chart may use the wrong range, cells, or denominator. **Check:** inspect references and independently recalculate a representative result.
  - **Stale chart:** A generated chart may link to a copied table rather than updated source data. **Check:** change a source value and verify the plotted result updates as intended.
  - **Plausible but incorrect anatomy:** A generated image may look convincing while depicting incorrect anatomy. **Check:** compare its structures and labels with a qualified reference.
  - Bottom message: **Check the final file and its export before release.**

- **Visual / Layout Suggestion:** Three side-by-side cards: **Wrong cells / Stale chart / Wrong anatomy**. Each contains a simple schematic, one short failure statement, and one matching check. Use generic cell-range and chart-link diagrams; mark any anatomical placeholder as schematic. Below them, retain a compact flow: **Approved source → AI edit → Artifact checks → Named release decision**. Treat these as possible failures, without adding an error rate or implying every product behaves identically.

- **Short script for presenter:** “Because the result appears inside a familiar file, it can feel finished. But a formula can point to the wrong cells, a chart can stop following the source, and a polished image can show incorrect anatomy. Inspect what the file actually contains.”

- **Source:** [Level 2 report](../02-integrate/report/main.pdf), “Spreadsheet meaning, formula mechanics, and lineage,” Figure `fig:sheet-lineage`, Table `tab:chart-provenance`, and “Scientific figures versus decorative images.”

## Page 17

- **Page title:** Scientific Figure ≠ Decorative Image

- **Objective of this page:** Explain that a scientific visual communicates checkable information, then distinguish its review requirements from those of a patient handout.

- **Content Outline:**
  - Opening message: **A research figure communicates scientific information; visual polish is not enough.**
  - **Left panel — PATIENT HANDOUT · Instructions for patients:** Build from approved instructions; do not invent rehabilitation dates or milestones; check wording, readability, and what the patient may infer from the illustration.
  - **Right panel — SCIENTIFIC FIGURE · Research evidence:** Check anatomy and labels; confirm orientation and implant configuration; reject invented text or details that merely look credible. Verify these against the original data or a qualified reference, with domain review.
  - Bottom message: **Every structure, label, and visual relationship can make a scientific claim.**

- **Visual / Layout Suggestion:** Follow the supplied second image: a prominent two-line title area, a short subtitle, and two large side-by-side white panels with blue header bars. The left panel contains a small illustrative handout and three checks. The right panel contains a small schematic and three grouped checks: **Anatomy + labels / Orientation + implants / Invented details + source review**. This grouping keeps all five requested failure categories visible. Label the handout “Illustrative; no schedule implied” and the schematic “Schematic only; not anatomical evidence.” Recreate the layout using the deck's existing style rather than embedding the reference screenshot.

- **Short script for presenter:** “รูปในงานวิจัยไม่ใช่แค่ภาพสวย แต่มันสื่อข้อมูลทางวิทยาศาสตร์ เราจึงต้องตรวจ anatomy, labels, orientation และ implant configuration รวมถึงตัวอักษรหรือรายละเอียดที่ดูน่าเชื่อถือแต่ไม่มีหลักฐานรองรับ ส่วนภาพสำหรับผู้ป่วยต้องสื่อคำแนะนำที่ได้รับการอนุมัติอย่างชัดเจน และไม่สร้างคำแนะนำใหม่ขึ้นมาเอง”

- **Source:** [Level 2 report](../02-integrate/report/main.pdf), “Canva and similar visual tools” and “Scientific figures versus decorative images,” especially Table `tab:figure-types` and “An eight-point figure record.”

## Page 18

- **Page title:** A convincing image can still fail scientific review

- **Objective of this page:** Pair the supplied failure example with a separate musculoskeletal evaluation to show why image review matters.

- **Content Outline:**
  - **Published failure example:** Show the supplied AI-generated rat illustration. Identify the nonsensical labels and implausible anatomical depiction as visible problems. Frontiers' statement of **16 February 2024** reports that it retracted the article after community feedback on AI-generated figures; reviewer concerns had been raised but the requested revisions were not addressed. [Publisher statement](https://www.frontiersin.org/news/2024/02/16/frontiers-statement-concerning-the-article-cellular-functions-of-spermatogonial-stem-cells).
  - **Separate musculoskeletal study — Ajmera et al., 2024:** Four panelists evaluated **24 ChatGPT-4 joint illustrations**, covering six joints with four illustrations per joint.
  - **24/24:** Rated below average for annotation under the study's rating rubric.
  - **24/24:** Also rated below average for usability in research papers. These are panel-rating outcomes from that study, not a current error rate for all image generators. [Study abstract](https://pubmed.ncbi.nlm.nih.gov/38438538/).
  - Bottom message: **Visual credibility does not establish scientific validity.**

- **Visual / Layout Suggestion:** Use approximately 60% of the content width for the supplied rat image, preserving its proportions and leaving erroneous labels visible. Caption it **“AI-generated figure from a retracted article — failure example”** and hyperlink the image or caption to the Frontiers statement. Add only two unobtrusive callouts: **Nonsensical labels** and **Implausible anatomy**. On the right, use a compact evidence panel headed **“Separate study: 24 musculoskeletal illustrations”**, with two large **24/24** findings and the corresponding outcome labels. Include Ajmera et al. (2024) and a clickable PubMed source. Keep the rat example and study visually distinct: the rat image was not one of the 24 evaluated joint illustrations.

- **Short script for presenter:** “This is a failure example from a retracted paper, not an anatomical reference. The meaningless labels are visible, but a subtler error could be harder to spot. Separately, a 2024 musculoskeletal study evaluated 24 ChatGPT-4 illustrations; every image fell below average for annotations and for use in a research paper.”

- **Source:** [Frontiers statement, 16 February 2024](https://www.frontiersin.org/news/2024/02/16/frontiers-statement-concerning-the-article-cellular-functions-of-spermatogonial-stem-cells); [Ajmera et al., “Validity of ChatGPT-generated musculoskeletal images,” Skeletal Radiology (2024), DOI: 10.1007/s00256-024-04638-y](https://pubmed.ncbi.nlm.nih.gov/38438538/); user-supplied rat image; [Level 2 report](../02-integrate/report/main.pdf), “What original image studies measured” and the Frontiers editorial-process example.
