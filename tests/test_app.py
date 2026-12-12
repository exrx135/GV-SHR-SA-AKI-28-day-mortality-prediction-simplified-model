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

def test_lab_panels_and_languages():
    from languages import LABELS
    from saaki23 import EXAMPLE
    app=AppTest.from_file(str(Path(__file__).resolve().parents[1]/"streamlit_app.py"),default_timeout=30).run()
    grouped = {
        "gly": ("shr", "gv"),
        "vitals": ("sbp", "dbp", "map", "hr", "rr"),
        "gas": ("ph", "lactate"),
        "renal": ("creat", "bun"),
        "electrolytes": ("sodium", "potassium", "chloride", "hco3", "anion_gap"),
        "cbc": ("hgb", "mchc", "rdw", "platelets"),
        "coag": ("pt", "ptt"),
    }
    app.button(key="example").click().run()
    for lang,words in LABELS.items():
        app.selectbox(key="language").set_value(lang).run()
        assert not app.exception
        titles=[m.value for m in app.markdown if 'class="section"' in m.value]
        assert len(titles)==7 and all(words[group] in title for title,group in zip(titles,grouped))
        assert len(app.number_input)==22 and len(app.selectbox)==2
        for widget,name in zip(app.number_input, (k for keys in grouped.values() for k in keys)):
            assert widget.key.endswith("_"+name) and widget.value==EXAMPLE[name]
        assert words["insulin"] in app.selectbox[1].label
        ribbon=next(m.value for m in app.markdown if 'class="ribbon"' in m.value)
        assert words["only"] in ribbon and words["notice"] in ribbon
        assert words["privacy"] not in ribbon
        assert any(c.value==words["privacy"] for c in app.expander[0].caption)
        assert not any(words["hgbNote"] in c.value for c in app.caption)
        assert sum(words["chemNote"] in c.value for c in app.caption)==1
        for widget in app.number_input:
            assert (words["hgbNote"] in (widget.help or ""))==widget.key.endswith("_hgb")
