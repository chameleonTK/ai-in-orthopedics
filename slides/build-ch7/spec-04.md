- **Page title:** Removing patient identifiers does not necessarily eliminate privacy risks
- **Objective of this page:** Explain the difference between redaction, pseudonymization, anonymization, and synthetic data.
- **Content Outline:**

| Data treatment   | Description                                    | Remaining concern                          |
| ---------------- | ---------------------------------------------- | ------------------------------------------ |
| Redaction        | Remove selected information                    | Other identifiers may remain               |
| Pseudonymization | Replace identifiers with codes                 | Records may still be linked to individuals |
| Anonymization    | Reduce identifiability sufficiently in context | Requires re-identification risk assessment |
| Synthetic case   | Independently create a fictional example       | Clinical facts still require verification  |

Medical imaging requires additional checks:

- DICOM metadata and private attributes.
- Burned-in text and overlays.
- Recognizable visual characteristics.
- Linkage with external information.

**Key Takeaway:** De-identification is a process requiring verification, not a single removal step.

- **Visual / Layout Suggestion:** Four horizontal examples of data treatment applied to a fictional patient record. Use a DICOM image illustration as a secondary visual demonstrating hidden metadata.
- **Short script for presenter:** “Replacing a patient's name with Patient A is generally not sufficient to demonstrate anonymity. Privacy protection requires consideration of the entire record and the context in which information will be shared.”
- **Source:** [DICOM PS3.15](https://dicom.nema.org/Medical/Dicom/current/output/chtml/part15/chapter_E.html?utm_source=chatgpt.com); [NIST SP 800-188](https://csrc.nist.gov/pubs/sp/800/188/final?utm_source=chatgpt.com); [Patel et al. (2023), Anonymization of Three-Dimensional CT Renderings](https://doi.org/10.1117/1.JMI.10.6.066501?utm_source=chatgpt.com).
