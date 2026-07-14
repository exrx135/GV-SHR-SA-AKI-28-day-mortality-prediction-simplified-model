# Verification report

## Scope

This revision changes only the Streamlit page layout and user-facing labels. The saved simplified LightGBM model, 15 exact model fields, preprocessing values, sigmoid calibration parameters, and fixed Youden threshold are unchanged.

## Automated checks

- `pytest -q`: **7 passed**
- Default language: English
- Supported language render checks: English, Chinese, French, Spanish, Japanese, Korean
- Number of numeric inputs: **15**
- Input layout: **five columns × three rows**
- Median-vector reference prediction: calibrated probability **0.06140973837681913**
- Fixed decision threshold: **0.08582491316776258**
- Prediction submission test: no exception; result metrics, individual explanation, and CSV download rendered
- Streamlit health endpoint: **ok**

## Layout checks

The rendered order is:

1. Title and language selector in the normal page flow
2. Intended population and diagnostic criteria
3. Collapsible input definitions and collection windows
4. Patient variables
5. Prediction result and individual explanation
6. Research-use limitation
7. Collapsible table of exact automatic-imputation medians

Held-out model-performance metrics are not rendered in the application.
