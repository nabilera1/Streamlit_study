"""Run from the repository root with python tests/check_apps.py."""
from pathlib import Path
from streamlit.testing.v1 import AppTest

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
