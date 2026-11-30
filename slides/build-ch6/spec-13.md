## **Page 66**

- **Page title:** The same model can produce very different clinical workloads
- **Objective of this page:** Explain the effect of disease prevalence on predictive values and false alerts.
- **Content Outline:**

&#x20; Consider a hypothetical fracture detection model with:

- Sensitivity: 90%.
- Specificity: 90%.
- Number of examinations: 1,000.

| Evaluation                | 10% fracture prevalence | 50% fracture prevalence |
| ------------------------- | ----------------------- | ----------------------- |
| True positives            | 90                      | 450                     |
| False positives           | 90                      | 50                      |
| True negatives            | 810                     | 450                     |
| False negatives           | 10                      | 50                      |
| Overall accuracy          | 90%                     | 90%                     |
| Positive predictive value | 50%                     | 90%                     |

&#x20; Despite identical sensitivity, specificity, and overall accuracy, the proportion of correct alerts differs substantially.

**Key Takeaway:** Clinical usefulness depends partly on the population in which the model is deployed.

\- **Visual / Layout Suggestion:** Two side-by-side confusion matrices. Emphasize 50% versus 90% positive predictive value using large typography.

Place the label **Illustrative calculation — not an actual clinical study** below the title.

- **Short script for presenter:** “In the lower-prevalence setting, half of the positive alerts are false positives, even though the model maintains 90% sensitivity and specificity. This can substantially affect clinical workload.”
- **Source:** [Sounderajah et al. (2025), STARD-AI](https://doi.org/10.1038/s41591-025-03953-8?utm_source=chatgpt.com). Numerical example is a synthetic calculation.

