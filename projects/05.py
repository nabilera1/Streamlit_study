import pandas as pd
import streamlit as st

st.title("교실 온도 관측소")
data = pd.DataFrame({
    "시각": [9, 10, 11, 12, 13, 14, 15],
    "교실": [21, 22, 24, 26, 27, 26, 25],
    "복도": [19, 20, 21, 23, 24, 24, 22],
})
st.caption("수업용 모의 측정값 · 단위 °C")
place = st.radio("장소", ["교실", "복도"], horizontal=True)
start, end = st.slider("시간 범위", 9, 15, (9, 15))
view = data[data["시각"].between(start, end)]
st.metric("평균 온도", f"{view[place].mean():.1f} °C")
if start == end:
    st.info("추세를 보려면 두 시각 이상 선택하세요.")
else:
    st.line_chart(view, x="시각", y=place)
st.dataframe(view[["시각", place]], hide_index=True)
