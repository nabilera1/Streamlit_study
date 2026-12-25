import streamlit as st
price = st.number_input("한 개 가격(원)", min_value=0, value=1200, step=100)

count = st.slider("개수", 1, 10, 3)
total = price * count

st.metric("합계", f"{total:,}원")
