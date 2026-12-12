# SA-AKI · 28-day in-hospital mortality

[Open the research calculator](https://gv-shr-sa-aki-28-day-mortality-prediction-simplified-model-hsd.streamlit.app/)

The URL is retained for manuscript continuity. The current predictor is the full 23-variable Extra Trees model, averaged across five fitted models. The older LightGBM assets are historical and are never loaded by this app.

**For research use only.** Risk estimates are for reference and should not directly guide diagnosis or treatment.

## Use

1. Choose the interface language. Select *Load example* to explore a simulated record or enter measurements manually. Omit names, record numbers and other identifying information.
2. Enter recorded insulin administration and the two glycemic measures. GV is a percentage, so a coefficient of variation of 0.245 is entered as 24.5. An alternative entry mode accepts the underlying summary measurements.
3. Use the median values in the 24 h ending at prediction. Leave unavailable fields blank. Review the missing and out-of-range flags.
4. Select *Calculate probability*. Results refer to death during the same hospitalization within 28 days after the prediction time. Editing inputs clears a previous estimate. A CSV can be downloaded for the entered values.

## Deployment

Run `streamlit run streamlit_app.py` after installing requirements. The owner configures the controlled model through the app's private Streamlit Secrets. The app authenticates the protected payload and uses a fixed field list. Only numeric arrays are loaded, with pickle disabled. A missing or invalid configuration disables scoring. There is no replacement model.

Do not commit credentials, encrypted model files, training data, individual predictions or patient examples. A fresh checkout alone can test the user interface but cannot reproduce estimates without authorized model access.

See [model specifications](MODEL_CARD.md) and [verification](VERIFICATION.md).
