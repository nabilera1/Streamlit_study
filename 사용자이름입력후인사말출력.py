import streamlit as st

st.title('간단한 입력 앱')

name = st.text_input('당신의 이름을 입력하세요:')

if st.button('인사하기'):
    st.write(f'안녕하세요, {name}님!')
