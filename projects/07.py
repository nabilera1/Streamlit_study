import pandas as pd
import streamlit as st

st.title("독서 목표 실험실")
if "logs" not in st.session_state:
    st.session_state.logs = pd.DataFrame({
        "요일": ["월", "화", "수", "목", "금"],
        "분": [10, 20, 0, 30, 15],
    })
goal = st.slider("주간 목표(분)", 30, 300, 150, 10)
edited = st.data_editor(
    st.session_state.logs, disabled=["요일"], hide_index=True,
    column_config={"분": st.column_config.NumberColumn(
        min_value=0, max_value=1440, step=1, required=True)},
)
total = int(edited["분"].sum())
st.metric("읽은 시간", f"{total}분")
st.progress(min(total / goal, 1.0))
if total >= goal:
    st.success("목표 달성!")
else:
    st.write(f"{goal - total}분 남았습니다.")
st.bar_chart(edited, x="요일", y="분", sort=False)
