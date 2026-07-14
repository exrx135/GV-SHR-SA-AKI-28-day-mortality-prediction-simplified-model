from __future__ import annotations

import io
import json
import sys
from pathlib import Path

import pandas as pd
import streamlit as st

ROOT = Path(__file__).resolve().parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from shr_gv_model.inference import ClinicalRiskModel

MODEL_DIR = ROOT / 'model'
CONFIG_DIR = ROOT / 'config'

translations = json.loads((CONFIG_DIR / 'translations.json').read_text(encoding='utf-8'))
feature_ui = json.loads((CONFIG_DIR / 'feature_ui.json').read_text(encoding='utf-8'))
model_config = json.loads((MODEL_DIR / 'model_config.json').read_text(encoding='utf-8'))
language_codes = ['en', 'zh', 'fr', 'es', 'ja', 'ko']

st.set_page_config(
    page_title=translations['ui']['en']['page_title'],
    page_icon='🩺',
    layout='wide',
    initial_sidebar_state='collapsed',
)

st.markdown(
    """
    <style>
    .block-container {
        padding-top: 1.9rem;
        padding-bottom: 2.2rem;
        max-width: 1500px;
    }
    div[data-testid="stMetricValue"] {font-size: 2.05rem;}
    div[data-testid="stSelectbox"] {margin-top: 0.15rem;}
    div[data-testid="stNumberInput"] label p {font-size: 0.91rem;}
    .small-muted {opacity: .75; font-size: .9rem;}
    </style>
    """,
    unsafe_allow_html=True,
)


@st.cache_resource
def load_model() -> ClinicalRiskModel:
    return ClinicalRiskModel(MODEL_DIR)


model = load_model()

# Keep the language selector in the normal document flow so it remains fully
# visible across browsers and zoom levels.
active_language = st.session_state.get('language_selector', 'en')
if active_language not in language_codes:
    active_language = 'en'
header_left, header_right = st.columns([5.5, 1.25], vertical_alignment='bottom')
with header_right:
    selected_language = st.selectbox(
        translations['ui'][active_language]['language_label'],
        options=language_codes,
        index=language_codes.index(active_language),
        format_func=lambda code: translations['ui'][code]['language_name'],
        key='language_selector',
    )

text = translations['ui'][selected_language]
labels = translations['features']
compact_labels = translations['compact_features']
definitions = translations['definitions']
units = translations['units']

with header_left:
    st.title(text['title'])

st.markdown(f"**{text['subtitle']}**")
st.info(f"**{text['eligibility_header']}**\n\n{text['eligibility_text']}")

with st.expander(text['definitions_header'], expanded=False):
    st.write(text['definitions_intro'])
    st.markdown(f"**{text['formula_header']}**")
    st.markdown(f"- {text['gv_formula']}\n- {text['shr_formula']}")
    definition_rows = [
        {
            text['feature']: labels[feature][selected_language],
            text['unit']: units[feature][selected_language],
            text['definition']: definitions[feature][selected_language],
        }
        for feature in feature_ui['input_order']
    ]
    st.dataframe(pd.DataFrame(definition_rows), width='stretch', hide_index=True)

st.subheader(text['input_header'])
st.caption(text['missing_note'])

if 'has_prediction' not in st.session_state:
    st.session_state['has_prediction'] = False

values: dict[str, float | None] = {}
with st.form('prediction_form', clear_on_submit=False):
    input_order = feature_ui['input_order']
    for row_start in range(0, len(input_order), 5):
        row_features = input_order[row_start:row_start + 5]
        columns = st.columns(5, gap='small')
        for column, feature in zip(columns, row_features):
            kwargs = {
                'label': f"{compact_labels[feature][selected_language]} ({units[feature][selected_language]})",
                'value': None,
                'step': float(feature_ui['steps'][feature]),
                'format': feature_ui['formats'].get(feature, '%.2f'),
                'help': (
                    f"{labels[feature][selected_language]}\n\n"
                    f"{definitions[feature][selected_language]}\n\n"
                    f"{text['model_field']}: {feature}"
                ),
                'key': f'input_{feature}',
            }
            limits = feature_ui.get('limits', {}).get(feature, {})
            if 'min' in limits:
                kwargs['min_value'] = float(limits['min'])
            if 'max' in limits:
                kwargs['max_value'] = float(limits['max'])
            with column:
                values[feature] = st.number_input(**kwargs)
    submitted = st.form_submit_button(text['predict'], type='primary', width='stretch')

if submitted:
    st.session_state['has_prediction'] = True

current_values = {feature: st.session_state.get(f'input_{feature}') for feature in model.features}

if st.session_state['has_prediction']:
    result = model.predict_one(current_values)
    st.subheader(text['result_header'])

    probability_col, threshold_col, status_col = st.columns([1.45, 1.0, 1.25])
    with probability_col:
        st.metric(text['predicted_probability'], f"{result.calibrated_probability * 100:.2f}%")
    with threshold_col:
        st.metric(text['decision_threshold'], f"{result.threshold * 100:.2f}%")
    with status_col:
        if result.predicted_class == 1:
            st.error(f"**{text['above_threshold']}**\n\n{text['positive_explanation']}")
        else:
            st.success(f"**{text['below_threshold']}**\n\n{text['negative_explanation']}")

    st.progress(min(max(result.calibrated_probability, 0.0), 1.0))
    details_left, details_right = st.columns(2)
    details_left.caption(f"{text['raw_probability']}: {result.raw_probability:.6f}")
    details_right.caption(f"{text['calibrated_probability']}: {result.calibrated_probability:.6f}")

    if result.imputed_fields:
        st.warning(
            f"**{text['imputation_header']}**\n\n"
            + text['imputation_text']
            + ' '
            + ', '.join(labels[f][selected_language] for f in result.imputed_fields)
        )
    else:
        st.success(text['no_imputation'])

    export_rows = [
        {
            'model_field': feature,
            'entered_value': current_values[feature],
            'effective_value': result.effective_values[feature],
            'unit': feature_ui['units'][feature],
            'median_imputed': feature in result.imputed_fields,
        }
        for feature in model.features
    ]
    export_rows.extend([
        {'model_field': 'raw_probability', 'entered_value': None, 'effective_value': result.raw_probability, 'unit': 'probability', 'median_imputed': False},
        {'model_field': 'calibrated_probability', 'entered_value': None, 'effective_value': result.calibrated_probability, 'unit': 'probability', 'median_imputed': False},
        {'model_field': 'decision_threshold', 'entered_value': None, 'effective_value': result.threshold, 'unit': 'probability', 'median_imputed': False},
        {'model_field': 'predicted_class', 'entered_value': None, 'effective_value': result.predicted_class, 'unit': '0/1', 'median_imputed': False},
    ])
    csv_buffer = io.StringIO()
    pd.DataFrame(export_rows).to_csv(csv_buffer, index=False)
    st.download_button(
        text['download'],
        data=csv_buffer.getvalue().encode('utf-8-sig'),
        file_name='shr_gv_sa_aki_simplified_prediction.csv',
        mime='text/csv',
    )

    st.subheader(text['explanation_header'])
    st.caption(text['explanation_note'])
    explanation = pd.DataFrame([
        {
            text['feature']: compact_labels[feature][selected_language],
            text['effective_value']: result.effective_values[feature],
            text['contribution']: contribution,
            text['direction']: text['increases'] if contribution >= 0 else text['decreases'],
        }
        for feature, contribution in result.feature_contributions.items()
    ])
    explanation['absolute_contribution'] = explanation[text['contribution']].abs()
    explanation = explanation.sort_values('absolute_contribution', ascending=False)
    st.bar_chart(
        explanation.head(10).set_index(text['feature'])[[text['contribution']]],
        horizontal=True,
    )
    st.dataframe(
        explanation.drop(columns='absolute_contribution'),
        width='stretch',
        hide_index=True,
    )

st.warning(f"**{text['disclaimer_title']}**\n\n{text['disclaimer']}")

# This is intentionally the final page section, as requested.
with st.expander(text['median_values_header'], expanded=False):
    st.caption(text['median_values_intro'])
    median_rows = [
        {
            text['feature']: labels[feature][selected_language],
            text['unit']: units[feature][selected_language],
            text['median_value']: model_config['preprocessing']['medians'][feature],
        }
        for feature in feature_ui['input_order']
    ]
    st.dataframe(pd.DataFrame(median_rows), width='stretch', hide_index=True)
