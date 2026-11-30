
- **Page title:** Let AI challenge your idea before it starts coding
- **Objective of this page:** Introduce `/grill-me` as a practical method for clarifying software requirements with Claude Code.
- **Content Outline:**

  **What is&#x20;**`/grill-me`**?**

  A community-developed agent skill that conducts a structured interview to uncover ambiguities, assumptions, and unresolved design decisions before implementation.

  **Instead of immediately requesting:**

  “Build me an orthopedic follow-up application.”

  **Start with:**
  ```
  /grill-me

  I want to develop an application that helps
  orthopedic surgeons manage postoperative
  follow-up schedules.
  ```
  **Example questions generated during the interview:**
  - Who will use the application?
  - Who determines the follow-up interval?
  - What information should users provide?
  - What happens if the proposed date falls on a weekend?
  - Should the application calculate dates or book appointments?
  - Should patient information be stored?
  - What constitutes an unacceptable error?

  **Expected outcome:**

  A clearer and more complete set of requirements before software development begins.
- **Visual / Layout Suggestion:** A simulated conversation between an orthopedic surgeon and Claude.

  Left column: Initial vague idea.

  Centre: Claude asking structured questions.

  Right column: Refined software specification containing intended users, requirements, constraints, and acceptance criteria.

  Highlight `/grill-me` in a terminal-style input box.
- **Short script for presenter:** “When we have a software idea, we often have not considered all the necessary design decisions. The grill-me skill reverses the interaction: instead of immediately generating code, Claude interviews us to identify what we have not yet specified. This is particularly valuable when translating clinical knowledge into software requirements.”
- **Source:** [Matt Pocock, Skills for Real Engineers — GitHub Repository](https://github.com/mattpocock/skills?utm_source=chatgpt.com); [Anthropic, Claude Code Best Practices](https://code.claude.com/docs/en/best-practices?utm_source=chatgpt.com).
- **Implementation note:** `/grill-me` is a third-party skill, not a standard built-in Claude Code command. It must be installed or otherwise configured before invocation. It helps elicit requirements but does not guarantee that those requirements are clinically complete or correct.&#x20;

  [image](https://www.google.com/s2/favicons?domain=https://github.com\&sz=32)

  GitHub



