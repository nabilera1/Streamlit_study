import streamlit as st

st.title("수업 도우미 채팅")
st.caption("키워드 규칙으로 답해요. 이름 등 개인정보는 입력하지 마세요.")
answers = {
    "실행": "터미널에서 python -m streamlit run app.py를 입력하세요.",
    "상태": "st.session_state에 값을 저장해 다음 실행에서 꺼내세요.",
    "캐시": "데이터 계산 함수 위에 @st.cache_data를 붙이세요.",
}
clear = st.button("기록 지우기")
if clear or "messages" not in st.session_state:
    st.session_state.messages = []
history = st.session_state.messages
question = st.chat_input("실행, 상태, 캐시 중 하나를 물어보세요", max_chars=200)
if question and question.strip():
    reply = next((v for k, v in answers.items() if k in question),
                 "실행, 상태, 캐시 중 어떤 내용인가요?")
    history.extend([("user", question), ("assistant", reply)])
    del history[:-20]
for role, text in history:
    with st.chat_message(role):
        st.text(text)
