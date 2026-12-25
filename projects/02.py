import streamlit as st

st.title("축제 예산 계산기")
budget = st.number_input("예산(원)", 0, 10000000, 50000, 1000)
count = st.slider("참가 인원", 1, 100, 20)
price = st.number_input("1인 비용(원)", 0, 100000, 2000, 100)
cost = count * price
left = budget - cost
a, b = st.columns(2)
a.metric("총비용", f"{cost:,}원")
b.metric("잔액", f"{left:,}원")
if left < 0:
    st.error(f"{-left:,}원이 부족합니다.")
else:
    st.success("예산 안에서 진행할 수 있어요.")
