import streamlit as st
subjects = ["체육", "미술", "정보"]
subject = st.selectbox("내일 첫 수업", subjects)

if subject == "체육":
    item = "운동화"
elif subject == "미술":
    item = "스케치북"
else:
    item = "노트북"
st.write("준비물", item)

ready = st.checkbox("가방에 넣었어요")
if ready:
    st.success("준비 완료!")
else:
    st.warning("준비물을 챙기세요.")
