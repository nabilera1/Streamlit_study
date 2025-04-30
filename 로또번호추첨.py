import streamlit as st
import random

st.title('로또 번호 추첨 앱')

# 미리 정해둔 당첨 번호 (예시)
winning_numbers = [3, 11, 16, 24, 35, 42]
winning_numbers.sort()

st.write('버튼을 누르면 무작위 로또 번호를 생성하고, 당첨 번호와 비교합니다.')

if st.button('번호 추첨'):
    # 무작위 번호 생성
    generated_numbers = random.sample(range(1, 46), 6)
    generated_numbers.sort()

    # 결과 출력
    st.subheader('당첨 번호')
    st.write(winning_numbers)

    st.subheader('생성된 내 번호')
    st.write(generated_numbers)

    # 일치 개수 계산
    matched = len(set(generated_numbers) & set(winning_numbers))
    st.write(f'맞은 개수: {matched}개')

    # 결과 메시지
    if matched == 6:
        st.success('축하합니다! 1등 당첨!')
    elif matched >= 3:
        st.info('축하합니다! 일부 번호 일치!')
    else:
        st.warning('아쉽지만 당첨되지 않았습니다.')




# import streamlit as st
# import random
#
# st.title('로또 번호 예측 앱')
#
# # 미리 지정한 당첨 번호 (예시)
# winning_numbers = [3, 11, 16, 24, 35, 42]
# winning_numbers.sort()
#
# st.write('버튼을 누르면 로또 번호 6개를 예측합니다.')
# st.write(f'당첨 번호는: {winning_numbers}')
#
# if st.button('번호 뽑기'):
#     my_numbers = random.sample(range(1, 46), 6)
#     my_numbers.sort()
#     st.write(f'내 번호: {my_numbers}')
#
#     if my_numbers == winning_numbers:
#         st.success('축하합니다! 모든 번호를 맞췄습니다! (당첨)')
#     else:
#         matched = len(set(my_numbers) & set(winning_numbers))
#         st.error(f'아쉽네요. {matched}개 맞았습니다. (실패)')
