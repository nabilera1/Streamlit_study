import random
import pandas as pd
import streamlit as st

st.title("주사위 확률 실험실")


@st.cache_data(ttl=600, max_entries=20)
def simulate(n, seed):
    rng = random.Random(seed)
    rolls = [rng.randint(1, 6) for _ in range(n)]
    return pd.DataFrame({
        "눈": list(range(1, 7)),
        "비율": [rolls.count(i) / n for i in range(1, 7)],
    })


n = st.select_slider("시행 횟수", options=[60, 600, 6000, 60000])
seed = st.number_input("시드", 0, 9999, 42)
table = simulate(n, seed)
st.bar_chart(table, x="눈", y="비율")
error = (table["비율"] - 1 / 6).abs().max()
st.metric("이론값과 최대 차이", f"{error * 100:.2f}%p")
if st.checkbox("비율 표 보기"):
    st.dataframe(table, hide_index=True)
