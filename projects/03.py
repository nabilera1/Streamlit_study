import random
import streamlit as st

st.title("숫자 탐정")
state = st.session_state
reset = st.button("새 게임")
if reset or "target" not in state:
    state.target = random.randint(1, 100)
    state.history = []

with st.form("guess"):
    number = st.number_input("예상 숫자", 1, 100)
    sent = st.form_submit_button("추리하기")

if sent and state.target not in state.history:
    state.history.append(number)
if state.history:
    last = state.history[-1]
    st.write("시도 기록", state.history)
    if last == state.target:
        st.success(f"{len(state.history)}번 만에 성공!")
    else:
        st.info("더 크게" if last < state.target else "더 작게")
