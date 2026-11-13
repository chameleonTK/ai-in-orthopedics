# Independent validation: Level 1 — ASK

Date: 8 November 2026. Report: `01-ask/report/main.tex` and its included parts. Scope: high-risk numerical, date, model, product, citation, and guideline claims in the introduction, five planned topics, summary, tables, figures, and bibliography. I checked **110 distinct factual elements** against opened original articles, original indexed abstracts where explicitly identified below, and official AAOS or vendor documents. The counts below include study design, denominators, exact model names, numerical results, dates, and source identity; they do not count repeated uses of the same fact in different paragraphs as new checks. For repeatedly cited papers, I also compared title, lead authors, year, and venue against the source record.

## Claim audit

| Source and topic | Checks | Factual elements checked and outcome |
|---|---:|---|
| [Caterson 2024](https://pmc.ncbi.nlm.nih.gov/articles/PMC10941106/) — practical letters | 6 | 15 scenarios; four elective and 11 fracture; first responses; three clinician raters; letter scores 8.7 versus 7.3; management scores 7.9 versus 6.8. Confirmed. |
| [Dagher 2024](https://pubmed.ncbi.nlm.nih.gov/39246048/) — guideline comparison | 5 | 100 vignettes, ten conditions, 90/100 AAOS concordance, 78/100 treating-plan concordance, and stated discordance categories. Confirmed. |
| [Travis 2025](https://pubmed.ncbi.nlm.nih.gov/41411518/) — patient explanations | 4 | Five questions for each of six procedures, 30 answers, mean adapted DISCERN 43.5/80, and abstract-reported accuracy and misleading/incomplete percentages. Matches the indexed original abstract; full text remains unverified. |
| [Kasapovic 2024](https://www.cureus.com/articles/254707-does-the-information-quality-of-chatgpt-meet-the-requirements-of-orthopedics-and-trauma-surgery.pdf) — patient information | 3 | 20 procedures, mean modified DISCERN 2.4/5, and 20% dangerous categorization. Confirmed against the original journal PDF. |
| [Arora 2024](https://pmc.ncbi.nlm.nih.gov/articles/PMC11344479/) — surgical questions | 5 | 25 questions, eight areas, three chatbots, six expert reviewers, composite ranking and scores, and reference-score contrast. Confirmed. |
| [Nassar 2026](https://pubmed.ncbi.nlm.nih.gov/41747019/) — readability | 4 | 806 materials, 86-item comparison subset, grade 8.6 to 6.1 English example, and higher Spanish hallucination finding. Confirmed; later-model analyses are correctly qualified. |
| [Gan 2024](https://www.jmir.org/2024/1/e57037/) — education | 6 | 1,051 MCQs, 742 correct, 83/142 case-analysis items, 129 randomized, 110 completers, and two-week/P=.04 trial result. Confirmed. The paper conflicts with itself on a test-score mean; the report correctly omits that mean. |
| [Wang 2024](https://pmc.ncbi.nlm.nih.gov/articles/PMC10879172/) — prompt design | 6 | 34 recommendations, four prompts, nine model configurations, five repetitions, best 62.9% overall, and 77.5% versus 30% strong-recommendation subgroup. Confirmed; κ range also checked. |
| [Széll 2026](https://pubmed.ncbi.nlm.nih.gov/42829621/) — guideline augmentation | 4 | 34 questions, three model generations, GPT-4o baseline 79.4%, and augmented 91.2%; LLM-judge design confirmed. Original indexed abstract only; full text remains unverified. |
| [Maharjan 2024](https://arxiv.org/abs/2402.19371) — medical benchmark | 4 | Four benchmarks, MedQA 72.6%, medical MMLU 81.7%, and open-source model setting. Confirmed; non-orthopedic applicability is stated. |
| [Goh 2024](https://pmc.ncbi.nlm.nih.gov/articles/PMC11519755/) — diagnostic reasoning | 4 | 50 physicians, 76% versus 74% median, adjusted +2 points with CI −4 to 8, and P=.60. Confirmed. |
| [Goh 2025](https://pmc.ncbi.nlm.nih.gov/articles/PMC12380382/) — management | 4 | 92 physicians, five simulated cases, adjusted +6.5 points with CI 2.7 to 10.2, and +119.3 seconds with CI 17.4 to 221.2. Confirmed. |
| [Everett 2026](https://pmc.ncbi.nlm.nih.gov/articles/PMC13222345/) — workflow order | 5 | 70 clinicians, AI-first 85%, AI-second 82%, conventional 75%, overall first-versus-second P=.22, and vignette-based design. Confirmed; the report correctly confines P=.22 to the overall score. |
| [Qazi 2026](https://pubmed.ncbi.nlm.nih.gov/42932681/) — erroneous advice | 4 | 44 physicians, 20-hour literacy course, 73.3% versus 84.9%, and adjusted −14.0 points with CI −18.9 to −9.1. Confirmed against the original indexed trial abstract. |
| [Kumar 2025](https://pmc.ncbi.nlm.nih.gov/articles/PMC12281245/) — resident writing | 3 | 36 residents, fixed manual then AI phase, and distinction between improved writing domains and nonsignificant problem-identification/methods results. Confirmed. |
| [Mendiratta 2025](https://esskajournals.onlinelibrary.wiley.com/doi/10.1002/jeo2.70135) — OITE | 3 | ChatGPT-3.5, 207 questions, and 100 correct (48.3%). Confirmed. |
| [Mamede 2012](https://asmepublications.onlinelibrary.wiley.com/doi/10.1111/j.1365-2923.2012.04217.x), [Mamede 2010](https://pubmed.ncbi.nlm.nih.gov/20841533/), [Li 2020](https://www.jstage.jst.go.jp/article/internalmedicine/59/24/59_4664-20/_article/-char/en) — reflection | 6 | Learner groups and delayed diagnostic results in 2012; first- and second-year residents and similar-case accuracy in 2010; 46 residents and incomplete repair of availability errors in 2020. Confirmed; all are general-medicine evidence. |
| [Dhuliawala 2023](https://arxiv.org/html/2309.11495v2) — Chain-of-Verification | 5 | Four stages, nonclinical datasets, Wikidata precision .17 to .36, MultiSpanQA F1 .39 to .48, and biography FactScore 55.9 to 71.4 under stated variants. Confirmed. |
| [Zhang 2023](https://arxiv.org/abs/2305.13534), [Liu 2024](https://arxiv.org/abs/2307.03172) — failure modes | 4 | Snowballing phenomenon and separate-query correction rates; lost-middle tasks and qualitative position effect. Confirmed; neither is presented as orthopedic outcome evidence. |
| [Bhattacharyya 2023](https://www.cureus.com/articles/158289-high-rates-of-fabricated-and-inaccurate-references-in-chatgpt-generated-medical-content.pdf) — citation quality | 4 | ChatGPT-3.5, 30 short papers, 115 references, and 47% fabricated/46% real inaccurate/7% fully accurate classification. Confirmed. |
| [Gravel 2023](https://pmc.ncbi.nlm.nih.gov/articles/PMC11975740/) — citation quality | 3 | 20 medical questions, 59 references, and 41 fabricated (69%). Confirmed. |
| [McCavitt 2026](https://pmc.ncbi.nlm.nih.gov/articles/PMC12854652/) — orthopedic citations | 5 | 19 hip-fracture recommendations, 228 advice requests, 228 reference requests, 2,556 cited publications, and 7.9% fabricated/1.1% exact guideline overlap. Confirmed; the 76.3% advice-accuracy figure was also checked. |
| [AAOS knee guideline](https://www.aaos.org/globalassets/quality-and-practice-resources/osteoarthritis-of-the-knee/oak3cpg.pdf), [hip guideline](https://www.aaos.org/hipfxcpg), [guideline index](https://www.aaos.org/quality/quality-programs/clinical-practice-guidelines/) | 6 | 2021 editions, knee exclusions, older-adult hip population, recommendation/clinical-judgment caveat, and dated index listing. Confirmed as of 8 November 2026; time-sensitive index uses `\chk`. |
| [OpenAI prompting](https://developers.openai.com/api/docs/guides/prompt-engineering), [reasoning](https://developers.openai.com/api/docs/guides/reasoning-best-practices), [accuracy](https://developers.openai.com/api/docs/guides/optimizing-llm-accuracy), [truth](https://help.openai.com/en/articles/8313428) | 5 | Nondeterminism, task/context/output guidance, reasoning-model instruction caveat, evaluation guidance, and possible fabricated references. Confirmed as current vendor guidance; `\chk` present where used. |
| [Anthropic prompting](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices) | 2 | Clear task/format and examples/delimiters. Confirmed as current vendor guidance; `\chk` present. |

## Corrections made

1. Changed `refs.bib` annotations for Travis and Széll from a blanket “Verified” label to `UNVERIFIED full text`, while stating that their numbers were checked against their indexed original abstracts. The report text already describes this limitation, so no prose change was needed.
2. Completed Everett's bibliography metadata as *npj Digital Medicine* **9**(1):409 and changed its URL to the accessible original full text at PMC. The report's numerical and interpretation claims were already correct.
3. Shortened the running title to `Asking AI in Orthopedics` so the header ends at a complete word; the report was rebuilt and the checker still passes.

No incorrect report number or unsupported clinical conclusion was found in the audited claims. I left Gan's internally inconsistent test-score mean out of the report. The two unused bibliography entries shown by `check_report.py` are cited in `research-notes.md`; one is the AAOS guideline landing page and one is the Google page already flagged there as inaccessible. They do not appear as report citations.

## Remaining UNVERIFIED

- Travis and Széll full methods and tables remain inaccessible. Only their indexed original abstracts were used for the report's limited claims.
- Gan's discrepant orthopedic test-score means cannot be resolved from the published paper alone; the report does not select one.
- The Google prompt-design page could not be opened in a usable form. It is cited only in research notes, not the PDF.
- The proposed six-field prompt, six-stage ASK chain, and think-first resident exercise have no direct orthopedic validation study. The report labels them as proposed designs rather than measured clinical benefits.

## Structure and PDF review

The five approved Level 1 topics appear in order after the introduction. Every section, including introduction and summary, ends with a `keytakeaways` box. The abstract accurately states the evidence limits and conclusions. Five conceptual figures and eight tables are labeled; numerical table entries trace to the sources above or to the explicitly synthetic exercise. A text scan found no TODO/FIXME or internal research-file paths in the PDF. After the bibliography edit, I rendered and visually inspected all four reference pages (PDF pages 29–32): citations are legible, links and the completed Everett entry wrap cleanly, and no overlap or clipping is visible.

Final gate: `python3 /Users/imtk/Desktop/skill-magic-creator/skills/research-report/scripts/check_report.py /Users/imtk/Desktop/AI\ in\ Orthopedics/01-ask/report` → `PASS`; 32 pages, seven sections, 214 citation instances, 35 bibliography entries, five figures, eight tables, seven takeaway boxes, two notes-only unused bibliography entries.

## Issues needing user decision

None for the current report. If the user later wants Gan's exact mean test score reported, the discrepancy requires author clarification or an explicit choice to quote only one version with a caveat.

## Practical-tool revision check (9 November 2026)

The later user request asked that Level 1 visibly name tools and show an executable orthopedic task. The report now adds an early ChatGPT/Gemini/Claude table and a copy-ready journal-club prompt whose output is a checked agenda and discrepancy list. Official source checks: [ChatGPT capabilities](https://help.openai.com/en/articles/9260256-chatgpt-capabilities-overview) confirms conversational explanation and document analysis; [Gemini Apps help](https://support.google.com/gemini/answer/14903178?hl=en) confirms file upload and analysis subject to account controls; [Claude help](https://support.claude.com/en/articles/8241126-upload-files-to-claude) confirms document attachment. These sources support the tool mechanics, not an orthopedic accuracy or benefit comparison. The example is explicitly illustrative and uses an open-access paper or approved nonpatient excerpt.

Rebuilt with XeLaTeX and inspected the rendered tool table (PDF page 6) and worked example (page 9). The example's full prompt now fits on one page. The final `check_report.py` gate is **PASS**: 33 A4 pages, 7 sections, 227 citation calls, 38 references, 5 figures, 9 tables, 7 takeaway boxes; the same two notes-only bibliography entries remain unused. The earlier metrics above document the original validation pass before this revision.
