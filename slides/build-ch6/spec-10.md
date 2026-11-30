## **Page 63**

- **Page title:** The quality of clinical AI depends on its data and reference standards
- **Objective of this page:** Explain the clinical responsibilities involved in dataset construction.
- **Content Outline:**

&#x20; Four foundations of a reliable clinical dataset:

- **Representativeness:** Include relevant patient groups, disease severity, anatomical variations, imaging devices, and acquisition settings.
- **Eligibility:** Define inclusion criteria, exclusion criteria, and unusable images.
- **Annotation:** Establish consistent labeling instructions and qualified clinical reviewers.
- **Reference standard:** Define how disagreement, uncertainty, and ambiguous findings are resolved.

&#x20; Example: Wrist fracture detection.

- Should suspected or equivocal fractures be labeled as positive?
- Who confirms the fracture diagnosis?
- Are additional imaging findings available?
- How should disagreement between reviewers be resolved?

**Key Takeaway:** AI learns from the labels and selection decisions made by humans.

- **Visual / Layout Suggestion:** Four quadrants with icons representing patient diversity, image selection, clinical annotation, and expert adjudication. Place a small synthetic radiograph in the annotation panel.
- **Short script for presenter:** “A model learns what we define as correct. If the dataset excludes difficult cases or the annotations reflect inconsistent clinical judgment, the resulting model may reproduce those weaknesses.”
- **Source:** [Tejani et al. (2024), CLAIM](https://doi.org/10.1148/ryai.240300?utm_source=chatgpt.com); [Lenskjold et al. (2024), Artificial Intelligence Tools Trained on Human-Labeled Data Reflect Human Biases](https://doi.org/10.1038/s41598-024-75752-z?utm_source=chatgpt.com); [STANDING Together Recommendations](https://www.datadiversity.org/standards?utm_source=chatgpt.com).

