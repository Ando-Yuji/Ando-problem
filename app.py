import streamlit as st
from sympy import isprime
import pandas as pd

st.title("安藤問題(弱い五十嵐問題)ソルバー")

# 数式の表示
st.latex(r"S = 3l + 5m")
st.write("ただし、条件は l + m = 2k + 1")

# 入力
k = st.number_input("k を入力", min_value=0, value=5)

# 計算
results = []
for m in range(2*k+2):
    l = 2*k+1-m
    s = 3*l + 5*m
    if isprime(s):
        results.append([l, m, s])

# 出力
st.write(f"解の個数: {len(results)}")

if results:
    df = pd.DataFrame(results, columns=["l", "m", "S"])
    st.dataframe(df)
