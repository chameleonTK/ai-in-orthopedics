## **Page 59**

- **Page title:** Detecting a fracture is not the same as understanding its anatomy
- **Objective of this page:** Demonstrate how a single AI system can perform differently across related tasks.
- **Content Outline:**
  - A study of AI-assisted distal radius fracture detection evaluated 188 patients from external trauma centres.

| Evaluation                         | Result            |
| ---------------------------------- | ----------------- |
| Fracture detection AUC             | 0.88              |
| Fracture detection sensitivity     | 82%               |
| Fracture detection specificity     | 89%               |
| Radius segmentation AP50           | Approximately 92% |
| Ulna segmentation AP50             | Approximately 89% |
| Fracture polygon segmentation AP50 | Approximately 25% |

- Subtle, nondisplaced intra-articular fractures remained challenging.
- Successful fracture detection does not guarantee accurate fracture localization or segmentation.

**Key Takeaway:** An AI model may identify an abnormality without accurately representing its anatomy.

\- **Visual / Layout Suggestion:** Three large radiographic examples across the page:

- Fracture detection: suspected abnormality highlighted.
- Bone segmentation: radius and ulna outlined.
- Fracture segmentation: illustrate the difficulty of delineating the fracture boundary.

Display the corresponding study metrics below each image. Use images from the original publication where permitted.

- **Short script for presenter:** “A model may correctly identify that a fracture exists while struggling to delineate its precise boundary. This distinction becomes particularly important when AI outputs are used for measurements or surgical planning.”
- **Source:** [Oude Nijhuis et al. (2025), An Open Source Convolutional Neural Network to Detect and Localize Distal Radius Fractures on Plain Radiographs](https://doi.org/10.1007/s00068-024-02731-4?utm_source=chatgpt.com).

