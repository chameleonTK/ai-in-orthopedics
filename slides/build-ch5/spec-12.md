
\- **Page title:** A validated clinical instrument does not automatically produce a validated application

\- **Objective of this page:** Demonstrate how to develop and verify a source-grounded patient-reported outcome measure application.

\- **Content Outline:**

**Example: PROMIS Physical Function Scoring Application**

| Specification              | Authoritative value      |
| -------------------------- | ------------------------ |
| Instrument                 | PROMIS Physical Function |
| Version                    | Adult Short Form 4a v2.0 |
| Example raw score          | 10                       |
| Expected T-score           | 34.4                     |
| Standard error             | 2.3                      |
| Corresponding 95% interval | 29.9–38.9                |

**Implementation requirements:**

- Use the correct instrument and version.
- Apply the authoritative scoring method.
- Handle missing responses according to the specified rules.
- Verify licensing and administration requirements.
- Display the result with its appropriate interpretation and uncertainty.

**Two separate questions:**

| Instrument validity                                 | Application validity                           |
| --------------------------------------------------- | ---------------------------------------------- |
| Does the instrument measure its intended construct? | Has the instrument been implemented correctly? |

*The numerical example is a published scoring fixture, not a patient observation or treatment threshold.*

\- **Visual / Layout Suggestion:** Show the source-to-output relationship.

&#x20; Published scoring manual → AI-generated application → Calculated result → Independent verification.

&#x20; Use a large mock-up of the scoring application alongside a highlighted excerpt of the scoring table.

\- **Short script for presenter:** “An established instrument may already have substantial validation evidence. However, when we implement that instrument in a new application, we must independently verify that the application reproduces the intended scoring rules and does not introduce new errors.”

\- **Source:** [HealthMeasures (2023), PROMIS Physical Function User Manual and Scoring Instructions](https://www.healthmeasures.net/images/PROMIS/manuals/Scoring_Manual_Only/PROMIS_Physical_Function_User_Manual_and_Scoring_Instructions_02202023.pdf?utm_source=chatgpt.com); [Lyman et al. (2016), Validation of KOOS, JR](https://doi.org/10.1007/s11999-016-4719-1?utm_source=chatgpt.com); [HealthMeasures, Licensing](https://healthmeasures.net/implement/steps-to-license/?utm_source=chatgpt.com).

