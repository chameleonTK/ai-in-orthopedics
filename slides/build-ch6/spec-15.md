## **Page 68**

- **Page title:** A model validated at one hospital may fail at another
- **Objective of this page:** Introduce generalizability, dataset shift, and post-deployment monitoring.
- **Content Outline:**

&#x20; Sources of dataset shift:

| Dimension         | Potential difference                                      |
| ----------------- | --------------------------------------------------------- |
| Population        | Age, disease severity, comorbidities                      |
| Equipment         | Scanner manufacturer and image quality                    |
| Acquisition       | Imaging protocol and positioning                          |
| Clinical practice | Referral patterns and diagnostic workflows                |
| Time              | Changes in equipment, procedures, and patient populations |

&#x20; Three evaluation requirements:

- **Internal validation:** Evaluate performance on held-out development data.
- **External validation:** Evaluate performance on independent populations or settings.
- **Post-deployment monitoring:** Detect performance deterioration and emerging failure patterns.

**Key Takeaway:** External validation is essential, but it cannot replace continuous monitoring.

- **Visual / Layout Suggestion:** Show a model developed at Hospital A and transferred to Hospitals B and C, with different populations and imaging equipment. Add a feedback loop labeled Monitoring → Review → Controlled Update.
- **Short script for presenter:** “A model may perform well at the hospital where it was developed because its data resemble the training environment. A different hospital can introduce new patient characteristics, equipment, or workflows that change its performance.”
- **Source:** [Bae et al. (2021)](https://doi.org/10.1007/s10278-021-00499-2?utm_source=chatgpt.com); [Badgeley et al. (2019), Deep Learning Predicts Hip Fracture Using Confounding Patient and Healthcare Variables](https://doi.org/10.1038/s41746-019-0105-1?utm_source=chatgpt.com); [IMDRF (2025)](https://www.imdrf.org/sites/default/files/2025-02/IMDRF_AIML%20WG_GMLP_N88%20Final.pdf?utm_source=chatgpt.com).

