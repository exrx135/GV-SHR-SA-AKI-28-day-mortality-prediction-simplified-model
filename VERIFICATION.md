# Verification of the study calculator

The frozen 23-predictor classifier was compared to the research predictions using the original held-out patient order within each cohort. The web inference implementation uses only fitted numeric arrays. It reproduced all 1,043 probabilities to an absolute tolerance of 1e-12 in batch and single-case tests.

| Evaluation | Patients | Deaths | AUROC | AUPRC | Brier |
|---|---:|---:|---:|---:|---:|
| MIMIC-IV internal test | 772 | 55 | 0.921 | 0.479 | 0.0522 |
| MIMIC-III CareVue temporal external validation | 271 | 41 | 0.801 | 0.443 | 0.1115 |

The application uses raw ensemble probabilities. All data in the public example are fictitious. Loading the unedited example and choosing Calculate gives 7.17%. Clearing lactate, pH and PTT in that example gives 7.56% and three imputation flags. These are software checks, not clinical estimates for a person.

The checks include blank handling, input bounds, rejection of invalid glucose series, a bad encryption key and comparisons with the original five frozen preprocessing and prediction pipelines. No patient-level material accompanies this page.

The optional compact server format preserves tree decisions. Each input to a split is evaluated in float32, as in the original predictor. The compact representation stores the largest float32 value at or below the original split threshold. The two adjacent representable values were checked at all 118,899 splits, and all 119,799 leaf probabilities matched exactly. The compact form also passed both single-record and batch comparisons on the same 1,043 held-out predictions with a maximum absolute difference of 2.23 × 10⁻¹⁶ or less.
