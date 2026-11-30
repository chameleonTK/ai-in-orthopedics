# Level 5 content and style review

Reviewer scope: new `assets/figures/prototype-ch5/slide-01.tex` through `slide-17.tex` only. Baseline report: `05-prototype/report/main.pdf` (32 PDF pages); approved design: `build-ch5/user-design.txt`. The 17 new slides map to final PDF pages 54–70. Original pages 52–53 remain; the extra checkpoint is intentional. Original preservation, full build checking and downstream page mapping are handled by the orchestrator.

Status: PASS. Content reviewed against the report and approved design; all 17 final rebuilt slides opened individually after the last corrections. No remaining clipping, card collisions, overlapping labels, two-line takeaway, or source/footer collision observed.

## Content coverage and source locators

| New / PDF page | Required topic and visible coverage | Report / supplemental evidence |
|---|---|---|
| 01 / 54 | PROTOTYPE checkpoint; test new ideas with coding agent | Report §1, PDF 5–6 |
| 02 / 55 | Traditional / AI-assisted paths, prompt-led creation, retained verification | §2, PDF 6–9; official Claude Code / Google sources |
| 03 / 56 | Four tools, features, typical purposes and outputs | §2.1 / Table 1, PDF 6–7 |
| 04 / 57 | Describe–generate–test–refine; independent acceptance criteria; human review | §3, PDF 10–13 |
| 05 / 58 | Bounded scheduler; 1 Nov 2026 + 14 calendar days = 15 Nov; invalid/missing inputs; no booking/messages | §2.2, PDF 7; supplied 14-day example, synthetic |
| 06 / 59 | `/grill-me` interview, assumptions, refined requirements; third-party installation and no completeness guarantee | User supplement; current Matt Pocock skill repository; official Claude practices |
| 07 / 60 | Colab / AI Studio / Lovable examples, native illustrative UI and synthetic data | §2, PDF 6–9; approved orthopedic examples |
| 08 / 61 | Expected acceptance matrix including month/year boundaries and invalid inputs; not executed passes | §3.2, PDF 11–12; supplied test cases |
| 09 / 62 | Juno public screenshot, Claude Code development versus runtime Claude models; vendor-reported 2-person team / 100,000+ users; no clinical-effectiveness inference | Anthropic customer case and public Juno website; provenance in IMAGE-SOURCES.md |
| 10 / 63 | Six practical orthopedic ideas; synthetic illustrations; verifiable tasks; no independent treatment decisions | §4, PDF 14–17 |
| 11 / 64 | Six clinical-calculator failure points; MedCalc 1,047 / 55 / 50.9%; GPT-4 one-shot CoT in 2024, not a current app error rate | §3.2, PDF 11–12; §5.2, PDF 18; original 2024 MedCalc paper |
| 12 / 65 | PROMIS Adult PF Short Form 4a v2.0, raw 10 → T 34.4, SE 2.3, 95% interval 29.9–38.9; version/missingness/licensing/uncertainty; fixture not patient | §5.2 / Table 4, PDF 18 (printed 17); current official 24-Nov-2025 manual p12 confirmed by orchestrator |
| 13 / 66 | Capture → validate → analyze → visualize; explicit synthetic CRF; 100/110/missing → mean105°, 2/3 measured; source traceability, units, inclusion/exclusion | §5.3–5.4, PDF 19–21; REDCap / CDISC |
| 14 / 67 | Technical function, usability/security, clinical purpose; six distinct evaluation dimensions; correct dates do not validate schedule | §6.1 / Table 6, PDF 21–22; IMDRF / FDA general principles |
| 15 / 68 | Polished interface versus hidden formula, denominator, access, storage, deployment and interpretation problems | §6, PDF 21–24; NIST / WCAG / Lovable |
| 16 / 69 | Five stakeholder roles and five-part handoff pack | §7 / Table 8, PDF 25–27; IMDRF / WHO |
| 17 / 70 | Six-stage idea-to-deployment progression, verification gate and multidisciplinary review | §7, PDF 25–28; IMDRF / WHO |

## Endpoint and claim audit

- Independently recalculated all three calendar examples using Python `date + timedelta(days=14)`: 2026-11-01 → 2026-11-15; 2026-11-25 → 2026-12-09; 2026-12-25 → 2027-01-08. Intervals are synthetic demonstration inputs, not clinical recommendations.
- Acceptance-table icons are explicitly expected behavior, not executed test results. No proposed scheduler, PROM app or research dashboard is claimed built, tested or deployed.
- MedCalc source checked against the original June 2024 paper: 1,047 instances, 55 tasks, best baseline GPT-4 one-shot chain-of-thought 50.9%. The visible historical qualifier prevents treating this as a current coding-agent/app error rate.
- PROMIS exact form/version and numeric fixture match report PDF18. No KOOS, JR numbers are mixed in. Missing-response and licensing requirements remain explicit. The source footer uses the current 2025 official manual rather than the dead legacy URL.
- Juno is clearly a vendor case; figures describe development and adoption, not clinical effectiveness, safety or regulatory compliance. The public symptom screen is a sourced product illustration, not patient evidence or a locally authenticated app demonstration.
- `/grill-me` is a third-party Matt Pocock skill requiring installation/configuration; requirements interviews do not establish clinical completeness.
- Six evaluation dimensions are a teaching synthesis, not one exact IMDRF taxonomy or a determination of Thai regulatory requirements.
- Research dashboard mean is (100+110)/2=105 degrees, with one missing value excluded. Corrected the dashboard label from “Visit recorded” to “Flexion recorded”: missing a flexion value does not prove a missed visit.

## Focused corrections

Kept existing 16/18 title, 10/11.5 heading, 9/10.5 body and 8/9 table font sizes, theme palette, source footer, takeaway and seven-level footer. No shared components or original versions edited.

- 04: revision marker moved inside the prototype drawing to remove collision with TEST heading.
- 05: clinical-problem and requirements text shortened to remain within cards.
- 06: interview/specification lists condensed to six lines without losing the requested decisions.
- 07: example labels condensed within the three cards; full meaning retained in notes.
- 09: enlarged real phone screenshot, added actual Juno wordmark, separated adoption number and label.
- 10: condensed miniature-card body text to remove line overflow.
- 13: corrected measurement denominator label as above.
- 14: shortened layer headings and descriptions, repositioned sections and expanded card bounds to prevent text collisions.
- 16: condensed stakeholder responsibilities and separated headings from body text.
- 17: stage labels changed to concise verbs to prevent neighbor collisions; shortened takeaway to a single line.

## Visual review log

- Opened all 17 initial full-deck PNGs individually and compared theme conventions with original pages 9, 10, 22 and 23.
- Opened all 17 pages of the first rebuilt 92-page candidate individually. Existing fixes removed the initial card/heading collisions. Remaining issues were isolated to 06 (one auto-wrapped list item), 09 (runtime sentence too close to metric card), 14 (right lower question exceeded card), and 17 (IDEA text too close to bottom).
- Opened all 17 final rebuilt PNGs individually after the last four corrections. Confirmed the interview list fits, Juno roles clear the metric cards, all six evaluation dimensions stay inside the cards, and the IDEA text has bottom padding. Body/heading sizes were retained.
- Final page-by-page result: 54 PASS; 55 PASS; 56 PASS; 57 PASS; 58 PASS; 59 PASS; 60 PASS; 61 PASS; 62 PASS; 63 PASS; 64 PASS; 65 PASS; 66 PASS; 67 PASS; 68 PASS; 69 PASS; 70 PASS.
- Final render location: `slides/build-ch5/validation/build/pages/page-54.png` through `page-70.png`. Full deck has 92 pages; independent original-file preservation/link checks remain the orchestrator's responsibility.

