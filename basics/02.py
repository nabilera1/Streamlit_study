import streamlit as st
name = st.text_input("별명", "하늘")

st.write("입력한 값", name)

name = name.strip()
st.write(f"{name}님, 반가워요!")
