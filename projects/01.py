import streamlit as st

st.title("동아리 명함")
name = st.text_input("별명", "하늘").strip()
club = st.selectbox("동아리", ["로봇", "환경", "방송"])
if not name:
    st.warning("별명을 입력하세요.")
    st.stop()

with st.container(border=True):
    st.caption(club + " 동아리")
    st.text(name)
    st.write("매주 수요일에 만나요!")
