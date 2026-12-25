from io import StringIO
import pandas as pd
import streamlit as st

st.title("걸음 수 CSV 클리닉")
sample = "day,steps\n월,4200\n화,미측정\n수,0\n목,7100"
st.code(sample, language="csv")
file = st.file_uploader("UTF-8 CSV · 1MB 이하", type="csv", max_upload_size=1)
try:
    raw = pd.read_csv(file if file is not None else StringIO(sample),
                      on_bad_lines="error")
except (ValueError, UnicodeError):
    st.error("인코딩과 쉼표 개수를 확인하세요.")
    st.stop()
if not {"day", "steps"}.issubset(raw.columns):
    st.error("day와 steps 열이 필요합니다.")
    st.stop()
steps = pd.to_numeric(raw["steps"], errors="coerce")
valid = steps.between(0, 100000) & (steps % 1 == 0)
clean = steps[valid].astype(int).rename("steps").reset_index(drop=True)
st.metric("제외한 행", len(raw) - len(clean))
if clean.empty:
    st.warning("0~100000 범위의 정수 기록이 없습니다.")
    st.stop()
st.metric("평균 걸음 수", f"{clean.mean():,.1f}")
st.dataframe(raw.loc[valid, ["day"]].assign(steps=clean.to_numpy()))
st.download_button("걸음 수만 저장", clean.to_csv(index=False),
                   "steps.csv", "text/csv")
