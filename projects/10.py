import pandas as pd
import streamlit as st

st.set_page_config(page_title="학교 전력 리포트", layout="wide")
st.sidebar.caption("가상 자료 · 월~금")
room = st.sidebar.selectbox("공간", ["교실", "과학실"])
limit = st.sidebar.slider("하루 목표(kWh)", 1, 50, 20)
data = pd.DataFrame({
    "요일": ["월", "화", "수", "목", "금"],
    "교실": [16, 21, 22, 18, 23],
    "과학실": [30, 25, 22, 26, 27],
})
report = data[["요일", room]].copy()
report["초과량"] = (report[room] - limit).clip(lower=0)


def summary():
    st.title(f"{room} 전력 현황")
    a, b = st.columns(2)
    a.metric("주간 사용량", f"{report[room].sum()} kWh")
    b.metric("목표 초과 일수", f"{(report['초과량'] > 0).sum()}일")
    st.bar_chart(report, x="요일", y=room, sort=False)


def detail():
    st.title("절약 계획")
    st.caption(f"{room} · 하루 목표 {limit} kWh")
    st.dataframe(report, hide_index=True)
    st.write(f"목표까지 줄일 양은 총 {report['초과량'].sum()} kWh입니다.")
    st.download_button("리포트 저장", report.to_csv(index=False).encode("utf-8-sig"),
                       "report.csv", "text/csv")


page = st.navigation([
    st.Page(summary, title="현황"),
    st.Page(detail, title="절약 계획"),
])
page.run()
