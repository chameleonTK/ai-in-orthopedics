# Independent validation — Level 4 AUTOMATE

Date: 8 November 2026. Report: `04-automate/report/main.tex` and its included parts.

## Claims checked

I independently checked **49 distinct high-risk factual elements** across the five approved sections against opened original papers and official documentation. Study denominators, model/configuration labels, numerical results, current Cowork behavior, and the scope of risk guidance were checked once each; repeated citations of the same fact were not counted again.

| Primary or official source | Elements checked | Result |
| --- | ---: | --- |
| [ReAct paper](https://arxiv.org/html/2210.03629v3) | 11 | Confirmed the reasoning/action/observation mechanism, PaLM-540B HotpotQA 27.4 and FEVER 60.9 versus acting-only 25.7 and 58.9, ReAct-to-CoT-SC 35.1, best-of-six ALFWorld 71% versus 45%, and WebShop 40.0% versus 30.1% with human 59.6%. The report keeps these benchmark settings separate from patient safety. |
| [WebArena](https://arxiv.org/html/2307.13854v4) and [GAIA](https://arxiv.org/abs/2311.12983) | 7 | Confirmed WebArena's 812 functional web tasks and 14.41% GPT-4 versus 78.24% human baseline, and GAIA's 466-question benchmark with 92% human versus 15% GPT-4-with-plugins result. No clinical inference is made. |
| [InjecAgent](https://arxiv.org/html/2403.02691) and [AgentDojo](https://arxiv.org/html/2406.13352) | 8 | Confirmed InjecAgent's 1,054 cases, 17 user tools, 62 attacker tools, 30 tested agents, and the 24% base versus 47% enhanced ReAct-prompted GPT-4 attack results; confirmed AgentDojo's 97 legitimate tasks and 629 security tests. The PDF correctly avoids treating these as hospital incident rates. |
| [Vivekanantha extraction study](https://pubmed.ncbi.nlm.nih.gov/42015569/), [Vivekanantha screening study](https://pubmed.ncbi.nlm.nih.gov/42159215/), and [de Geofroy comparison](https://pubmed.ncbi.nlm.nih.gov/42956996/) | 9 | Confirmed eight ACL revision papers, 48 fields each, 315/384 both-correct and 365/384 at-least-one-correct fields; screening sensitivities 100%, 93.3%, 93.3% across three topics; low reference concordance of 41/947 and 14/882 in the comparison study. These are bounded research components, not an end-to-end orthopedic-agent trial. |
| [Anthropic Cowork architecture](https://support.claude.com/en/articles/14479288-claude-cowork-architecture-overview) and [safety guidance](https://support.claude.com/en/articles/13364135-use-claude-cowork-safely) | 7 | Confirmed cloud sessions as the documented default, local-file access through connected folders and the desktop bridge, processing of opened local files on Anthropic servers in cloud mode, existing local execution, the three approval modes, and explicit approval before permanent deletion. Actual hospital configuration remains unknown. |
| [Goh et al. diagnostic trial](https://pmc.ncbi.nlm.nih.gov/articles/PMC11519755/) and [Gaube et al. advice experiment](https://pmc.ncbi.nlm.nih.gov/articles/PMC7896064/) | 4 | Confirmed the 50-physician vignette setting, median 76% versus 74%, adjusted two-point difference with CI crossing zero, and the finding that inaccurate chest-radiograph advice reduced performance regardless of AI/human source label. Neither study tested an orthopedic agent gate. |
| [NIST AI RMF Core](https://airc.nist.gov/airmf-resources/airmf/5-sec-core/) and [OWASP Excessive Agency](https://genai.owasp.org/llmrisk/llm062025-excessive-agency/) | 3 | Confirmed Govern/Map/Measure/Manage as NIST's contextual framework and OWASP's distinct excessive-functionality, permission, and autonomy causes. The report's action-risk matrix is labeled a proposed synthesis, not a rule or measured scale. |

Titles, lead authors, year, and venue were also checked for the repeatedly cited ReAct, WebArena, GAIA, InjecAgent, AgentDojo, Goh, Gaube, and orthopedic research papers from their opened records.

## Corrections applied

No numerical or source-support correction was needed in the checked claims. The benchmark table and Cowork paragraphs already carry the necessary condition and access-date limits.

## Structure and visual review

- `check_report.py` **PASS** after the later practical revision: 33 pages, seven sections, 282 citation calls, 36 used references, nine figures, eight tables, seven takeaway boxes.
- The five approved topic sections appear in order and end with takeaway boxes. No missing glyph, undefined citation, TODO, or overfull box above the skill threshold was found.
- Independently inspected rendered pages 7, 23, and 31 (agent-loop diagrams, control table, and bibliography) before revision, then rendered and inspected revised pages 5 and 11 containing the new platform map and Cowork exercise. Labels and references are legible, with no overlap. The writer inspected all figure and table pages before handoff.

The later user-requested practical revision added a Cowork-versus-developer-runtime task table and an exact three-public-paper journal-club instruction with outputs and stop rules. Cowork capabilities were checked against opened Anthropic product and help pages. The distinct OpenAI Agents SDK option was checked against its [official human-in-the-loop page](https://openai.github.io/openai-agents-python/human_in_the_loop/) and [tracing page](https://openai.github.io/openai-agents-python/tracing/); the new bibliography entry uses the original SDK documentation. The proposed exercise was not run or evaluated as an orthopedic intervention. The 315/384 and 365/384 ACL-field figures were already verified from the original indexed study above.

## Remaining UNVERIFIED

- No end-to-end controlled orthopedic trial establishes that a flexible agent improves a complete research or administrative workflow. The cited orthopedic papers evaluate bounded extraction, screening, or reference tasks.
- Several orthopedic results were accessible from original indexed abstracts rather than full methods/tables; the report does not invent extra protocol details.
- Cowork capabilities, execution mode, permissions, and data terms can change. The cited official pages were checked on 8 November 2026; the organization's actual plan and settings are unknown.
- Local hospital approval rules, data contracts, incident routes, and ICH applicability to a particular Thai research project were not supplied.

## Issues needing user decision

None to complete the report. Deploying a real agent with patient or research records would require the institution to specify approved data classes, execution mode, tools, approvers, and incident handling.
