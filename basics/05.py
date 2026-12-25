import streamlit as st
st.title("체험 수업 신청 연습")
name = st.text_input("별명").strip()
topic = st.selectbox("체험 수업", ["코딩", "사진"])

if not name:
    st.warning("별명을 입력해 주세요.")
    st.stop()

if st.button("미리 보기"):
    with st.container(border=True):
        st.caption("신청 내용")
        st.write(f"{name}님이 고른 수업은 {topic}입니다.")
st.caption("연습 화면입니다. 신청 정보는 저장되지 않습니다.")
