import streamlit as st
import random

st.title('무작위 숫자 생성기')

st.write('버튼을 누르면 1부터 100 사이의 숫자 하나가 나옵니다.')

if st.button('숫자 뽑기'):
    number = random.randint(1, 100)
    st.write(f'무작위 숫자: {number}')
