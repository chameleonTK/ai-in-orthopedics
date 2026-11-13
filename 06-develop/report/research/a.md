# Level 6 DEVELOP — Research group a (topics 1–2)

Scope: original orthopedic imaging, alignment, implant, gait, and range-of-motion studies. Sources were opened on 2026-11-08. Examples below are synthetic and are for explaining research design, not patient management. A performance figure belongs to the study's population, acquisition method, reference standard, threshold, and test set; it must not be transferred to a new hospital without validation.

## 1. Orthopedic use cases: fracture detection, osteoarthritis grading, segmentation, landmarks, alignment, implant identification, and pre-operative planning.

### Definitions and clinical target

- **Detection** answers whether a target is present (e.g., distal radius fracture on a wrist radiograph). **Localization** returns a box or point; **segmentation** returns a pixel-level region. A model may perform well at detection while poorly tracing the fracture line. Oude Nijhuis et al. evaluated both on radiographs, and their results demonstrate this distinction directly. [@oudenijhuis2025radius]
- **Grading** assigns an ordinal category such as Kellgren–Lawrence (KL) 0–4. Exact five-class agreement is a different and harder task than binary KL 0–1 versus KL 2–4 discrimination. Vaattovaara et al. tested the same knee radiographs under both definitions. [@vaattovaara2025knee]
- **Measurement** locates anatomical landmarks and computes a physical angle or distance from them. Erne et al. used segmentation to crop a full-leg image, detected landmarks, projected the points back to the original image, and computed alignment angles; a failure to find the talus could prevent a particular parameter from being computed. This is an upstream-to-downstream dependency, not a direct clinical treatment recommendation. [@erne2022alignment]
- **Identification** predicts a known implant manufacturer or model, a constrained classification problem relevant to revision planning. Patel et al. used AP hip/knee radiographs and surgical records for labels. Identification of an implant is not the same as selecting the correct revision procedure. [@patel2021implants]
- **Pre-operative planning** may use detected anatomy, implant identity, measurements, and clinician goals. The source studies establish component tasks and registry creation. They do not establish that a full autonomous operative plan improves outcomes. Rouzrokh et al. built a THA radiography registry and angle-measurement pipeline; it was a retrospective annotation study, not a trial of surgical decisions. [@rouzrokh2022registry]

### Mechanism: from image to decision, step by step

1. Clinician specifies the intended use: which patient and image, which decision will change, and the error that matters most. A wrist-fracture triage aid, KL research grader, and implant catalog search have different endpoints and risk. [@oudenijhuis2025radius] [@vaattovaara2025knee] [@patel2021implants]
2. Acquire an image under a defined protocol: AP/lateral wrist, weight-bearing knee, full-leg radiograph, or postoperative THA view. The view is part of the model input, not a trivial formatting detail. Oude Nijhuis et al. noted that oblique wrist views differed between sites, and the model assessed a single view while clinicians could use multiple views. [@oudenijhuis2025radius]
3. Create a reference: surgeon consensus for fracture presence, reader consensus for KL grade, surgical record for implant identity, or repeat expert measurements for alignment. These references have distinct uncertainty and potential errors. [@oudenijhuis2025radius] [@vaattovaara2025knee] [@patel2021implants] [@erne2022alignment]
4. Run an image pipeline: quality screening; image/region selection; detection or segmentation; feature or landmark localization; classification/measurement; optional visual cue. Rouzrokh et al. separated radiograph appearance classification, laterality/implant detection, and acetabular measurement. Erne et al. used five CNN stages for alignment measurement. [@rouzrokh2022registry] [@erne2022alignment]
5. Evaluate the output against the reference on a held-out set, report non-output cases and clinically important failures, then test at independent sites before workflow use. For an imaging aid, report clinician-alone, AI-alone, and clinician-with-AI evidence separately. The cited Level 6 imaging studies mostly establish model or measurement performance, not patient outcomes. [@oudenijhuis2025radius] [@erne2022alignment]

### Evidence table for the writer

| Original source and locator | Data/reference/test | Measured result | Boundary |
| --- | --- | --- | --- |
| Oude Nijhuis et al., Methods/Results §§ internal/external validation | Mask R-CNN trained on 659 wrist radiographs. Internal 190 patients/498 images; external 188 patients/376 images from two other trauma centres. Three-surgeon consensus for fracture presence. | Internal AUC 0.93, sensitivity 85%, specificity 96%; external AUC 0.88, sensitivity 82%, specificity 89%. External fracture polygon-segmentation AP50 ≈25 versus radius ≈92 and ulna ≈89. | The abstract says external accuracy 82%, while detailed Results and Discussion say 84%; avoid using external accuracy without explaining this inconsistency. Poor-quality images and other fractures were excluded. Subtle nondisplaced intra-articular fractures were difficult. [@oudenijhuis2025radius] |
| Bae et al., Abstract/Results Table 2 | 4,189 hip/pelvic AP images from two tertiary hospitals, 1,109 positive (332 non-displaced, 777 displaced), with fixed internal threshold applied externally. | Internal test AUC 0.999, sensitivity 0.966, specificity 0.993; external AUC 0.977, sensitivity 0.939, specificity 0.982. External sensitivity for difficult cases was 0.861, lower than 0.985 for easy cases. | External hospital performance declined; no physician-with-AI outcome or diagnostic-time comparison. Age/sex matching was incomplete. [@bae2021femoral] |
| Ye et al., Abstract and Methods | Acetabular fracture model; 1,120 patients at development hospital and 86 at two external hospitals; 10 clinician comparators. | External model sensitivity 0.872, specificity 0.988, accuracy 0.930; clinician means 0.735, 0.909, 0.822. | External set small and excludes poor images/occluded acetabula; retrospective model-versus-reader comparison does not show assistance benefit. [@ye2023acetabular] |
| Vaattovaara et al., Methods §2 and Tables 1–2 | Knee model trained on MOST, validated on OAI, tested on 208 knees from 106 Oulu subjects. Consensus mean of three radiologists and one orthopedic surgeon. | Five-class balanced accuracy 0.693 (95% CI 0.631–0.741), AUC 0.886; binary KL 0–1 versus 2–4 balanced accuracy 0.902 (95% CI 0.859–0.937), AUC 0.967. KL1 sensitivity 0.372; KL4 sensitivity 1.000, but only nine reference KL4 knees. | One external acquisition setting, mild-disease skew, small extreme-grade cells. “Comparable to readers” is task- and reader-dependent; paper notes fellow/senior radiologist outperformed software on binary OA diagnosis. [@vaattovaara2025knee] |
| Patel et al., Abstract and Fig. 1 | 427 knee and 922 hip AP radiographs covering 12 implant models from 650 patients at one centre. An unseen balanced set of 180 images and five senior orthopedic specialists with a reference gallery. | Ensemble accuracy 178/180 = 98.9%; top-three 180/180; specialist median 137/180 = 76.1%. | Retrospective, deliberately balanced, limited implant library and centre. The result identifies models; it does not validate patient outcome or broad catalog coverage. [@patel2021implants] |
| Rouzrokh et al., Abstract/Methods/Results | 846,988 DICOM files from 20,378 THA patients over 2000–2020; random 5,000-image human comparison; classifier and detector for radiograph appearance before acetabular angle measurement. | 209,332 files (24.7%) excluded as non-hip/pelvic or corrupt; four-view registry curated in under eight hours; radiograph appearance classification accuracy 99.9%. | Registry throughput/appearance metrics are not angle measurement accuracy or improved surgical planning. Single institution. [@rouzrokh2022registry] |
| Erne et al., Methods §§2.7–2.9 and Results §§3.1, 3.4–3.5 | Full-leg weight-bearing AP radiographs from 119 TKA patients, final 95 preoperative and 105 postoperative after exclusions; five-CNN segmentation/landmark pipeline against manual measurement. | Some preoperative parameters computable in 98.9% of images, others 92.6%; postoperative detection 92.4–97.1% across parameters. AI–rater ICC examples: 0.99 for mFAmTA/FSAmTA, but mLDFA 0.83 preop and 0.85 postop. | Uncomputed measurements matter; image positioning and contracture errors remain. Postoperative images had one human rater only. [@erne2022alignment] |
| Simon et al., Abstract | 295 long-leg radiographs from 284 adults, single-centre retrospective AI-versus-expert comparison. | AI output on 98.0%; standardized mean absolute deviation 0.39–2.19° for angles, 1.45–5.00 mm for lengths; ICC ≥0.87; mean reading time 130 s faster. | “Overall accuracy 89.2%” in the abstract depends on the study's tolerance-based definition; use physical error and output rate instead. [@simon2022knee] |

### Worked synthetic example: a full-leg alignment aid

Suppose an orthopedic team wants an automated hip–knee–ankle measurement on weight-bearing full-leg AP radiographs. The endpoint is **agreement in degrees with a pre-specified expert reference**, and a second endpoint is **the proportion of images on which the system returns a measurement**. An image first passes a view and quality check; the model segments relevant bone/implant structures, identifies hip/knee/ankle landmarks, and computes the angle from projected landmark coordinates. The clinician reviews source image, point locations, calculated angle, and any no-output state before the measurement enters a plan. This sequence follows the architecture and failure modes in Erne et al.; no synthetic result value is claimed. [@erne2022alignment]

### Misconceptions and trade-offs

- A high detection AUC does not imply a precise fracture mask; Oude Nijhuis et al.'s external detection AUC was 0.88 while fracture polygon AP50 was about 25. [@oudenijhuis2025radius]
- A high binary OA AUC does not imply reliable grade-1 labeling; Vaattovaara et al.'s KL1 sensitivity was 0.372 on an external set. [@vaattovaara2025knee]
- A model outperforming readers on a balanced retrospective image set is not evidence that adding it to the clinical team improves outcomes. Patel et al. tested unaided model and expert accuracy for a narrow catalog; the patient workflow remains untested. [@patel2021implants]
- A pipeline may be accurate only when it produces an output. The alignment studies show non-output cases and the need to report them explicitly. [@erne2022alignment] [@simon2022knee]
- Local adaptation may help generalization, but Bae et al. explicitly observed external sensitivity below the internal result; retraining is itself a new development and validation cycle. [@bae2021femoral]

### Suggested visuals

1. **Task ladder**: imaging input → detection/classification → box/mask/landmark → angle or identity → clinician decision. Conceptual only; cite the source task definitions. [@oudenijhuis2025radius] [@erne2022alignment] [@patel2021implants]
2. **External performance comparison**: a small table with exact internal/external sensitivity and AUC for Oude Nijhuis and Bae. Cite their detailed Results; note that denominators and tasks differ, so do not pool or rank. [@oudenijhuis2025radius] [@bae2021femoral]
3. **OA class imbalance**: reproduce the five human-consensus grade counts from Vaattovaara Table 1 (20, 94, 56, 29, 9) and per-grade sensitivity from Table 2; axis/legend must state external 208-knee sample. [@vaattovaara2025knee]
4. **Alignment failure propagation**: segmentation/crop → landmark → angle, with no-output branch. Use Erne Fig. 1 and Results §3.4 as conceptual source, redraw rather than copy. [@erne2022alignment]

```keytakeaways
- Define the clinical decision before selecting an image model.
- Detection, localization, grading, measurement, and planning require different evidence.
- External testing and hard-case performance matter more than a headline score.
- Report no-output cases and errors propagated from landmarks to measurements.
- Retrospective model accuracy does not establish improved patient care.
```

## 2. Motion and rehabilitation use cases: gait, posture, range of motion, video, wearables, and monitoring.

### Definitions and measurement chain

- **Gait measurement** extracts step timing, speed, symmetry, acceleration, or joint trajectories. **Range of motion (ROM)** estimates an angle under a particular movement protocol. **Monitoring** repeats measurements over time. **Rehabilitation decision support** would have to interpret these measures and change care. The cited studies mostly validate measurement or track association, not the last step. [@ghaffari2025gait] [@willi2026shoulder] [@kayaalp2019knee]
- A camera pipeline captures frames, estimates body keypoints or a 3D skeleton, projects them to joint coordinates, and derives angles or gait events. Cao et al. compared a multi-view depth-camera system with marker-based Vicon in injured ankles; Willi et al. compared single-camera shoulder estimates with optical motion capture. Their camera geometries are not interchangeable. [@cao2026ankle] [@willi2026shoulder]
- An inertial sensor records acceleration/angular motion at a known location. Sensor orientation, attachment, calibration, activity detection, segmentation into walking bouts, feature extraction, and missing-data handling all affect the final variable. Kayaalp et al. physically compared a two-IMU knee system with motion capture; Ghaffari et al. used a single thigh accelerometer and proprietary gait detection during free-living TKA recovery. [@kayaalp2019knee] [@ghaffari2025gait]
- A smartphone may use embedded inertial sensors and a proprietary gait algorithm. Thai et al. validated several variables in healthy adults, then observed TKA trajectories in a separate small cohort. The validation population and the clinical monitoring population were not the same. [@thai2026smartphone]

### Evidence: validity, responsiveness, and patient outcomes are separate

| Original source and locator | Data/comparator | Measured result | What it does **not** establish |
| --- | --- | --- | --- |
| Kayaalp et al., Abstract/Methods/Results | Two-IMU knee wearable; 13 healthy adults, five 10-m walking trials; simultaneous Vicon motion capture. | Walking waveform correlation r=0.96 between systems; RMS error 5.17°; separate 10-subject test–retest correlation r=0.95. | No demonstration of diagnostic benefit or postoperative monitoring accuracy in patients. [@kayaalp2019knee] |
| Koul et al., Abstract | Video-based knee goniometer compared with physiotherapist universal goniometer in 26 healthy adults; three device repeats per person. | Flexion/extension ICC 0.98/0.87; Bland–Altman mean differences −3.50°/0.78°. | No symptomatic or postoperative patient validation, nor improved rehabilitation outcome. [@koul2025goniometer] |
| Willi et al., Abstract | Single-camera video shoulder ROM compared with optical capture and surgeon visual estimate in 36 patients with unilateral shoulder pathology; optimal and 10° camera offset. | Small group mean differences, but individual limits of agreement about ±20° for most movements and wider than ±30° for internal rotation. | Small mean bias is not precise enough to guarantee an individual patient's angle; controlled camera conditions. [@willi2026shoulder] |
| Cao et al., Abstract/Methods | Multi-view depth-camera markerless gait system compared with Vicon in 60 patients with ankle injuries on treadmill. | Twelve spatiotemporal parameters ICC 0.738–0.999; mean ankle ICC ≈0.839 versus hip ≈0.947; systematic −3.19° bias in injured-ankle sagittal plane. | Treadmill agreement does not establish free-living accuracy or better treatment decisions. [@cao2026ankle] |
| Thai et al., Abstract/Results | Smartphone gait parameters versus motion capture in 17 healthy adults; separate serial measures in 11 TKA patients preop, two and six weeks postop. | Cadence and velocity had the strongest reported associations; step width the weakest. Gait velocity changed between preop and two weeks (p=0.011) and between two and six weeks (p=0.005). | The TKA cohort was too small for broad recovery claims; the app was not validated against motion capture in that TKA cohort. [@thai2026smartphone] |
| Ghaffari et al., Methods/Results §§3.2, 3.4–3.7 | Prospective observational 31 unilateral TKA patients, continuous thigh accelerometry from two weeks preop to 90 days postop; weekly EQ-5D-3L. | Sensor daily data missing <1%; PROM participant-week missing mean 16.2%; only 17 had complete weekly PROMs. Acceleration profiles changed after surgery and approached baseline by day 90. Exploratory LASSO models for weekly PROM improvement had AUC 0.80/0.81. | No randomized intervention or proof that acting on alerts improves recovery; the predictive result used a small complete-PROM subset. [@ghaffari2025gait] |
| Mehta et al., Abstract/Table 2/Discussion | Pragmatic randomized trial of step monitor + pain texts + milestones + clinician connection after hip/knee arthroplasty; 242 analyzed. **Not an AI-specific intervention.** | Discharge home 56.8% intervention versus 57.3% control (p=.95); rehospitalization 3.4% versus 12.2% (p=.01); gamification did not raise steps. | The compound program cannot isolate the wearable's effect, and the primary outcome was negative. This is a direct counterexample to “more tracking always improves recovery.” [@mehta2020remote] |
| Jung et al., Abstract | Small randomized TKA trial, women only, 24 wearable-feedback versus 25 conventional self-directed rehabilitation participants analyzed, 3/6/12-week assessments. **Not clearly an AI-model intervention.** | Mixed-effect analysis reported differences favoring wearable-feedback on selected WOMAC, EQ-5D-5L, and KOOS subscales at measured weeks. | Retrospective trial registration, small single-sex sample, multiple subscales, and a bundled feedback program limit generalization and do not establish an AI algorithm's independent benefit. [@jung2025wearable] |

### Worked synthetic example: monitoring after knee arthroplasty

A research team proposes thigh-accelerometer monitoring after TKA. It first defines the raw sensor placement, walking-bout detector, adherence threshold, daily features, baseline period, and missing-data report. It checks measurement against a relevant reference in **TKA patients**, then tests whether feature change tracks an independently collected PROM without leakage between repeated observations from the same patient. If it proposes an alert or rehabilitation change, it must prospectively compare the resulting clinical pathway with usual care, including harms from false alerts and missed deterioration. Ghaffari et al. support the association and trajectory stage, while Mehta et al. show that adding remote monitoring does not automatically improve a selected primary clinical outcome. This is a proposed evaluation sequence, not a tested treatment protocol. [@ghaffari2025gait] [@mehta2020remote]

### Misconceptions and trade-offs

- **Correlation is not agreement.** Kayaalp et al.'s r=0.96 during walking and Willi et al.'s small group mean difference must be read alongside absolute errors or limits of agreement; individual decisions may need tighter tolerance. [@kayaalp2019knee] [@willi2026shoulder]
- **Healthy-adult validity does not prove patient validity.** Koul and Kayaalp studied healthy adults. Thai et al.'s motion-capture comparison was in 17 healthy adults, while the TKA recovery cohort was only 11 patients. [@koul2025goniometer] [@kayaalp2019knee] [@thai2026smartphone]
- **Measured recovery is not improved recovery.** Ghaffari et al. described trajectories and PROM association without assigning interventions. The Mehta trial tested a clinical program but no specific AI model; its primary outcome did not improve. [@ghaffari2025gait] [@mehta2020remote]
- **Posture and gait are not synonymous.** The evidence table covers gait and joint ROM; posture inference from uncontrolled home video should be presented as a separate, unverified application unless direct original validation is found.
- **No-output and missingness may be informative.** Ghaffari et al. excluded frail patients and those unable to use a smartphone, despite low sensor-data missingness among enrolled participants; the deployed population may differ. [@ghaffari2025gait]

### Suggested visuals

1. **Measurement-to-benefit ladder**: raw sensor/video → extracted movement feature → agreement with reference → longitudinal responsiveness → decision change → patient outcome. Label each cited study at its tested rung, leaving untested rungs blank. [@kayaalp2019knee] [@willi2026shoulder] [@ghaffari2025gait] [@mehta2020remote]
2. **Modality table**: single-camera, multi-view depth camera, thigh accelerometer, knee IMU, phone IMU. Columns: anatomical target, comparator, sample, setting, and key failure. All values from the evidence table. [@willi2026shoulder] [@cao2026ankle] [@ghaffari2025gait] [@kayaalp2019knee] [@thai2026smartphone]
3. **Two-trial contrast**: Mehta's primary null outcome versus Jung's selected favorable patient-reported subscales. Do not pool because interventions, participants, and outcome choices differ. [@mehta2020remote] [@jung2025wearable]

```keytakeaways
- Validate movement measurement in the intended patient group and setting.
- Correlation and small mean bias can hide large individual errors.
- Wearable data may track recovery without improving it.
- Report adherence, no-output cases, and missing PROMs.
- Trial the decision pathway before claiming patient benefit.
```

## Open questions / UNVERIFIED claims

- Oude Nijhuis et al. give external distal-radius detection accuracy as **82% in the abstract** but **84% in detailed Results/Discussion**. The notes use sensitivity, specificity, and AUC; the writer should avoid an accuracy figure or explicitly flag the internal source inconsistency. [@oudenijhuis2025radius]
- Direct primary evidence for **general home-video posture analysis** in orthopedic rehabilitation was not established in this pass; do not infer it from treadmill gait or clinic ROM validation.
- The named ROM, gait, and remote-monitoring products are research examples as evaluated in their cited studies. Current product availability, approvals, and clinical indications were not verified and should not be asserted.
- Mehta and Jung tested bundled remote-monitoring or rehabilitation interventions; whether their systems used a machine-learning model is not established. They should support patient-outcome comparisons for monitoring, not claims of AI-model efficacy. [@mehta2020remote] [@jung2025wearable]
