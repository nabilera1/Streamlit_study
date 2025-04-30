import streamlit as st
import random

st.title('숫자 맞추기 게임')

number = random.randint(1, 100)
guess = st.number_input('1부터 100 사이 숫자 입력', 1, 100)

if st.button('결과 확인'):
    if guess == number:
        st.success('정답입니다!')
    else:
        st.error(f'틀렸습니다. 정답은 {number}입니다.')
