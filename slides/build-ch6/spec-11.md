## **Page 64**

- **Page title:** Data leakage can make an unreliable model appear highly accurate
- **Objective of this page:** Explain patient-level partitioning and independent evaluation.
- **Content Outline:**

**Incorrect approach: Image-level splitting**

- Different images from the same patient appear in training and testing datasets.
- The model may learn patient-specific characteristics.
- Reported performance may be artificially optimistic.

**Correct approach: Patient-level splitting**

- All related images and examinations from one patient remain in the same partition.
- Training data develop the model.
- Validation data support model selection and threshold tuning.
- Test data remain independent until final evaluation.

&#x20; External validation should additionally examine independent institutions, devices, or time periods.

\- **Visual / Layout Suggestion:** Two contrasting diagrams.

&#x20; Left: Images from Patient A distributed across training and testing partitions, marked with a red cross.

&#x20; Right: All images from Patient A assigned to one partition, marked with a green check.

&#x20; Use illustrative training, validation, and test proportions only if needed.

- **Short script for presenter:** “If two radiographs from the same patient appear in both training and testing data, the model may indirectly recognize characteristics it has already encountered. Patient-level separation helps prevent this form of leakage.”
- **Source:** [Bradshaw et al. (2023), A Guide to Cross-Validation for Artificial Intelligence in Medical Imaging](https://doi.org/10.1148/ryai.220232?utm_source=chatgpt.com); [Yagis et al. (2021), Effect of Data Leakage in Brain MRI Classification](https://doi.org/10.1038/s41598-021-01681-w?utm_source=chatgpt.com).

