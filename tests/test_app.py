from pathlib import Path

from streamlit.testing.v1 import AppTest

ROOT = Path(__file__).resolve().parents[1]


def test_app_starts_in_english_with_15_inputs_and_new_layout():
    app = AppTest.from_file(str(ROOT / 'streamlit_app.py')).run(timeout=30)
    assert not app.exception
    assert app.selectbox[0].value == 'en'
    assert any('28-Day ICU Mortality Risk Calculator' in title.value for title in app.title)
    assert len(app.number_input) == 15
    assert app.number_input[0].label.startswith('Age')
    assert app.number_input[4].label.startswith('GV')
    assert app.number_input[5].label.startswith('SHR')
    assert not any('Held-out test performance' in str(item.value) for item in app.markdown)


def test_all_supported_languages_render_without_exception():
    app = AppTest.from_file(str(ROOT / 'streamlit_app.py')).run(timeout=30)
    for language in ['zh', 'fr', 'es', 'ja', 'ko']:
        app.selectbox[0].set_value(language)
        app.run(timeout=30)
        assert not app.exception
        assert len(app.number_input) == 15
