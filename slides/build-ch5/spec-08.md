
\- **Page title:** A generated application must behave correctly, including when something goes wrong

\- **Objective of this page:** Demonstrate the importance of independent acceptance testing.

\- **Content Outline:**

**Example: Testing the Follow-up Scheduler**

| Test case                   | Expected behavior     |
| --------------------------- | --------------------- |
| 1 Nov + 14 days             | 15 Nov                |
| 25 Nov + 14 days            | 9 Dec                 |
| 25 Dec + 14 days            | 8 Jan, following year |
| Missing operative date      | Display an error      |
| Invalid date                | Reject the input      |
| Negative follow-up interval | Reject the input      |

**Three principles:**

- Specify expected results before examining generated outputs.
- Test normal, boundary, and invalid cases.
- Ensure unexpected inputs do not produce misleading results.

**Key takeaway:** AI-generated tests should not be the sole authority for determining whether AI-generated code is correct.

\- **Visual / Layout Suggestion:** Left side: Example application interface.

&#x20; Right side: Acceptance-test matrix with green checkmarks for expected behavior and red warning icons for invalid cases.

&#x20; Include a prominent distinction:

*Looks correct ≠ Works correctly.*

\- **Short script for presenter:** “A generated application may appear to work when we enter a normal example. The important question is whether it continues to behave correctly when the inputs are incomplete, invalid, or unexpected.”

\- **Source:** [Anthropic, Claude Code Best Practices](https://code.claude.com/docs/en/best-practices?utm_source=chatgpt.com); [NIST (2022), Secure Software Development Framework](https://doi.org/10.6028/NIST.SP.800-218?utm_source=chatgpt.com).

