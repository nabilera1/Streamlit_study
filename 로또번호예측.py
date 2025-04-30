import streamlit as st
import random

st.title('로또 번호 예측 앱')

st.write('버튼을 누르면 로또 번호 6개를 예측합니다.')
st.write('(1부터 45 사이의 숫자, 중복 없음)')

if st.button('번호 뽑기'):
    lotto_numbers = random.sample(range(1, 46), 6)
    lotto_numbers.sort()
    st.write(f'예측된 로또 번호: {lotto_numbers}')
