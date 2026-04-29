import streamlit as st
import pandas as pd

data = pd.read_csv("data_processed/Online Retail.csv")

st.set_page_config(
    page_title="Home",
    page_icon="🏠",
)

st.write("# Welcome to Streamlit! 👋")
