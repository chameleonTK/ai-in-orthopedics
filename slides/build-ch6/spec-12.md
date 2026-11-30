## **Page 65**

- **Page title:** Different clinical AI tasks require different evaluation metrics
- **Objective of this page:** Introduce task-specific evaluation without unnecessary mathematical complexity.
- **Content Outline:**

| AI task                   | Evaluation metrics                         | Clinical interpretation              |
| ------------------------- | ------------------------------------------ | ------------------------------------ |
| Fracture detection        | Sensitivity, specificity, AUC              | Missed fractures and false alerts    |
| OA grading                | Grade-specific performance, weighted kappa | Agreement with clinical grading      |
| Segmentation              | Dice score, IoU, boundary error            | Anatomical overlap and accuracy      |
| Landmark detection        | Distance error                             | Accuracy of landmark positioning     |
| Alignment measurement     | Angular error, agreement                   | Measurement reliability              |
| Risk prediction           | Discrimination and calibration             | Reliability of predicted risk        |
| Rehabilitation monitoring | Measurement error, missingness             | Reliability of recovery measurements |

**Key Takeaway:** Select evaluation metrics according to the clinical output and the consequences of error.

- **Visual / Layout Suggestion:** Use a clean comparison table with a small icon representing each AI task. Highlight sensitivity, calibration, and measurement error in teal.
- **Short script for presenter:** “There is no universal accuracy metric for clinical AI. A fracture detector must be evaluated differently from a segmentation model or a system that estimates a patient's probability of complications.”
- **Source:** [Sounderajah et al. (2025), STARD-AI](https://doi.org/10.1038/s41591-025-03953-8?utm_source=chatgpt.com); [Collins et al. (2024), TRIPOD+AI](https://doi.org/10.1136/bmj-2023-078378?utm_source=chatgpt.com); [Tejani et al. (2024), CLAIM](https://doi.org/10.1148/ryai.240300?utm_source=chatgpt.com).

