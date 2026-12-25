import pandas as pd
import streamlit as st

st.title("도서 검색대")
books = pd.DataFrame({
    "제목": ["별을 찾아서", "파이썬 실험", "작은 별", "로봇의 하루"],
    "분류": ["과학", "과학", "소설", "소설"],
    "쪽수": [210, 180, 120, 250],
})
kinds = st.multiselect("분류", ["과학", "소설"], default=["과학", "소설"])
word = st.text_input("제목 검색").strip()
mask = books["분류"].isin(kinds) & books["제목"].str.contains(word, regex=False)
result = books[mask].sort_values("쪽수")
st.metric("검색 결과", f"{len(result)}권")
if result.empty:
    st.info("분류를 선택하거나 검색어를 줄여 보세요.")
else:
    st.dataframe(result, hide_index=True)
