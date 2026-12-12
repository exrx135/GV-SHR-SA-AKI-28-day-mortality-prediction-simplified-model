from pathlib import Path
from streamlit.testing.v1 import AppTest

def test_research_mode():
    app=AppTest.from_file(str(Path(__file__).resolve().parents[1]/"streamlit_app.py"),default_timeout=30).run()
    assert not app.exception
    assert len(app.number_input)==22
    assert len(app.selectbox)==2
    assert app.selectbox[0].value=="en"
    app.button(key="example").click().run()
    assert not app.exception
    assert all(x.value is not None for x in app.number_input)
    if not app.button(key="run_model").disabled:
        app.button(key="run_model").click().run()
        assert any("7.17%" in x.value for x in app.markdown)
    app.button(key="reset").click().run()
    assert not app.exception
    assert all(v.value is None for v in app.number_input)
