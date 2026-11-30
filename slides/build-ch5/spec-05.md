
- **Page title:** A good application begins with a well-defined problem
- **Objective of this page:** Demonstrate how clinicians can translate an everyday problem into software requirements.
- **Content Outline:**

  **Example: Orthopedic Follow-up Scheduler**

  **Problem**

  Calculating follow-up dates and organizing appointment information manually can be repetitive and time-consuming.

  **Proposed application**
  - Input an operative date.
  - Input a clinician-specified follow-up interval.
  - Calculate the proposed follow-up date.
  - Display the result for review.

  **Required behavior**

  \| Input | Example |\
  \|---|---|\
  \| Operative date | 1 November 2026 |\
  \| Follow-up interval | 14 calendar days |\
  \| Expected output | 15 November 2026 |

  **Failure conditions**
  - Invalid date.
  - Missing follow-up interval.
  - Invalid interval.

  The application must not book appointments or send patient messages.

  *All example data are synthetic. The 14-day interval is a demonstration input, not a clinical recommendation.*
- **Visual / Layout Suggestion:** Three-column layout.

  Left: Clinical problem.

  Centre: Input fields and software requirements.

  Right: Mock-up of a simple follow-up date calculator.
- **Short script for presenter:** “Instead of asking AI to build a hospital management system, start with a narrowly defined problem. Here, the clinician specifies the follow-up interval and the software performs the date calculation.”
- **Source:** [FDA (2023), Content of Premarket Submissions for Device Software Functions](https://www.fda.gov/regulatory-information/search-fda-guidance-documents/content-premarket-submissions-device-software-functions?utm_source=chatgpt.com); [Anthropic, Claude Code Best Practices](https://code.claude.com/docs/en/best-practices?utm_source=chatgpt.com).

