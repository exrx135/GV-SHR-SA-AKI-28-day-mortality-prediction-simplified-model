# Model specifications

## Scope and timing

The endpoint is death in the index hospitalization within 28 days after the later of SA-AKI confirmation and 24 hours after ICU admission. Alive discharge ends follow-up for in-hospital death. The population comprised first ICU stays during first admissions among patients aged over 18 years without pregnancy or maintenance dialysis. A new KDIGO AKI episode at or within seven days of Sepsis-3 onset qualified. Previous AKI required documented recovery before a new episode. Patients were alive and in the ICU at prediction time.

## Input contract

- Recorded insulin administration during the preceding 24 hours is coded 1. A 0 means no qualifying record in that window.
- SHR is the first qualifying glucose of the hospital admission in mg/dL divided by (28.7 × HbA1c in percent − 46.7). The glucose can precede ICU entry. The most recent eligible HbA1c was sampled between 30 days before ICU admission and prediction and had to be available by prediction. In CareVue, sample time served as a proxy when result times were unavailable.
- GV is 100 × sample standard deviation / mean glucose over at least three distinct measurement times in the preceding 24 hours. Use every qualifying time. The app takes a percentage or computes it from summaries.
- The remaining 20 measurements are medians in the preceding 24 hours available at prediction. Units and field order are defined in `saaki23.py`. For early confirmation the window covers the first ICU day. Serum creatinine is in mg/dL, urea nitrogen in mg/dL, hemoglobin in g/dL, platelets in thousands per microliter.
- Laboratory panels reflect the source of measurements used in these cohorts. Observed lactate values were from the blood gas panel (50813), as was pH (50820). Creatinine and blood urea nitrogen are grouped under renal chemistry. Sodium, potassium, chloride, bicarbonate (50882) and anion gap (50868) are chemistry results. Enter the reported anion gap. The calculator does not recompute it from the medians of the electrolytes.
- Hemoglobin is entered once under complete blood count. Its median pools eligible hematology (51222) and blood gas (50811) results. MCHC, RDW and platelet count are grouped with hemoglobin. PT and PTT have a separate coagulation panel. The display groups do not require simultaneous sampling.
- As an interface safeguard, insulin record status, SHR, GV and at least one of the remaining measurements are required. In direct entry mode the user is responsible for verifying the input windows and the glucose count.

## Inference

The full Extra Trees algorithm was selected by five-fold out-of-fold AUROC in development. The model retained the observed class proportions. Five iterative imputers were fitted on resampled development data (3,088 patients), using feature medians for initialization. Each completion uses the saved sequence of regressions and clips imputed results to development bounds. The corresponding frozen scaler and 180-tree classifier produce a probability. The reported value is the unweighted average of the five probabilities. There is no online updating, post-hoc recalibration or use of a treatment threshold.

The interface identifies missing entries, flags values outside empirical development ranges without replacing observations, and blocks invalid required inputs. Neither type of flag is a predictor. Development ranges are not clinical reference intervals.

## Limitations

Eligibility depended on glucose monitoring and HbA1c availability. The historical CareVue cohort is from the same healthcare system and had 41 events. Underestimation of average risk and imperfect calibration limit individual interpretation. Independent multicenter validation is needed. No bedside recommendations are provided.
