"""Run from the repository root with python tests/check_apps.py."""
from pathlib import Path
from streamlit.testing.v1 import AppTest

basics = Path(__file__).resolve().parents[1] / "basics"
for i in range(1, 6):
    source = (basics / f"{i:02}.py").read_text(encoding="utf8")
    steps = source.strip().split("\n\n")
    assert len(steps) == 3
    for n in range(1, 4):
        app = AppTest.from_string("\n\n".join(steps[:n]), default_timeout=60).run()
        assert not app.exception, app.exception
    if i == 1:
        assert app.title[0].value == "오늘의 교실"
    elif i == 2:
        app.text_input[0].set_value(" 바다 ").run()
        assert app.markdown[-1].value == "바다님, 반가워요!"
    elif i == 3:
        assert app.metric[0].value == "3,600원"
        app.slider[0].set_value(4).run()
        assert app.metric[0].value == "4,800원"
    elif i == 4:
        app.selectbox[0].select("미술").run()
        assert "스케치북" in app.markdown[0].value
        app.checkbox[0].check().run()
        assert app.success and not app.warning
    else:
        app.text_input[0].set_value(" ").run()
        assert app.warning and not app.button
        app.text_input[0].set_value("달").run()
        app.button[0].click().run()
        assert "달님" in app.markdown[0].value
        app.selectbox[0].select("사진").run()
        assert not app.markdown
    assert not app.exception, app.exception
    print("basic", i, "OK")

root = Path(__file__).resolve().parents[1] / "projects"
for i in range(1, 11):
    app = AppTest.from_file(str(root / f"{i:02}.py"), default_timeout=60).run()
    assert not app.exception, app.exception
    if i == 1:
        app.text_input[0].set_value(" ").run()
        assert app.warning
    elif i == 2:
        app.slider[0].set_value(26).run()
        assert app.error
    elif i == 3:
        app.number_input[0].set_value(app.session_state["target"])
        app.button[1].click().run()
        assert app.success
        app.button[0].click().run()
        assert not app.session_state["history"]
    elif i == 4:
        app.text_input[0].set_value("별").run()
        assert app.metric[0].value == "2권"
    elif i == 5:
        app.slider[0].set_range(9, 9).run()
        assert app.info
    elif i == 6:
        assert app.metric[1].value == "3,766.7"
    elif i == 7:
        app.slider[0].set_value(30).run()
        assert app.success
    elif i == 8:
        app.checkbox[0].check().run()
        assert abs(app.dataframe[0].value["비율"].sum() - 1) < 1e-9
    elif i == 9:
        app.chat_input[0].set_value("상태").run()
        assert len(app.chat_message) == 2
    else:
        app.selectbox[0].select("과학실").run()
        assert app.metric[0].value == "130 kWh"
    assert not app.exception, app.exception
    print(i, "OK")
