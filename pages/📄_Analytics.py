import streamlit as st
from tools.query_functions import get_sales_per_period, top_10, get_filtered_data
import pandas as pd


st.set_page_config(page_title="analytics",
                   page_icon="📄",
                   )

data = pd.read_csv("data_processed/Online Retail.csv")

with st.sidebar:
    start_date = st.date_input("Start Date", value="2010-01-01")
    end_date = st.date_input("End Date", value="2012-02-28")
    st.divider()
    period = st.radio(label="Period", options=["Day", "Month", "Year"], horizontal=True)
    st.divider()
    general_or_country = st.radio(label="Sales", options=["General", "By Country"], horizontal=True)
    country_selection = st.selectbox(label="Country", options=data["Country"].unique(), disabled=(general_or_country == "General"))

    # Data Processing
    query = get_filtered_data(data, start_date=str(start_date), end_date=str(end_date), country=(country_selection if general_or_country != "General" else "General"))
    
    sales_per_period = get_sales_per_period(query, period=period.lower())
    top_10_products = top_10(query, "StockCode")
    top_10_clients = top_10(query, "CustomerID")
    top_10_Invoices = top_10(query, "InvoiceNo")

with st.container():
    st.title("Sales Analytics")
    
    with st.container(border=True, horizontal=True):
        with st.container():
            st.metric("Total Sales",f"{sales_per_period["Total Sales"].sum():,.2f} €")
            st.metric("Average Sales per Period",f"{sales_per_period["Total Sales"].mean():,.2f} €")
        with st.container():
            st.metric("Quantities Sold", f"{query["Quantity"].sum():,} Und")
            st.metric("Sales per Item", f"{(sales_per_period["Total Sales"].sum()/query["Quantity"].sum()):,.2f} €")
    
    with st.container(horizontal=True):
        with st.container(horizontal_alignment="center"):
            st.subheader("Sales per Period", text_alignment="center")
            st.dataframe(data=sales_per_period, hide_index=True, width=300)
        with st.container(horizontal_alignment="center"):
            st.subheader("Best Sellers", text_alignment="center")
            st.dataframe(data=top_10_products, hide_index=True, width=300)
    
    with st.container(horizontal=True):
        with st.container(horizontal_alignment="center"):
            st.subheader("Highest Sales", text_alignment="center")
            st.dataframe(data=top_10_Invoices, hide_index=True, width=300)
        with st.container(horizontal_alignment="center"):
            st.subheader("Best Clients", text_alignment="center")
            st.dataframe(data=top_10_clients, hide_index=True, width=300)
    