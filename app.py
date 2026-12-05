import streamlit as st
import pandas as pd
import datetime

st.set_page_config(page_title="量化竞价选股", page_icon="📈")
st.title("📈 9:25 竞价选股工作台")
st.write(f"更新时间: {datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")

try:
    # 读取同目录下的 picks.json
    df = pd.read_json("picks.json")
    st.dataframe(df, use_container_width=True)
except Exception as e:
    st.warning("暂未获取到今日的 picks.json 数据，或者数据格式有误。")