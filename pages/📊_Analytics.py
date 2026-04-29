import streamlit as st
from tools.query_functions import get_sales_per_period, best_sellers
import pandas as pd


st.set_page_config(page_title="analytics",
                   page_icon="📊",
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

with st.container():
    st.title("Sales Analytics")
    sales_per_period = get_sales_per_period(data, start_date=str(start_date), end_date=str(end_date), period=period.lower(), country=(country_selection if general_or_country != "General" else "General"))[0]
    query = get_sales_per_period(data, start_date=str(start_date), end_date=str(end_date), period=period.lower(), country=(country_selection if general_or_country != "General" else "General"))[1]
    products = best_sellers(data, str(start_date), str(end_date), country=(country_selection if country_selection != "General" and general_or_country != "General" else "General"))
    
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
            st.subheader("Best Sellers Top 10", text_alignment="center")
            st.dataframe(data=products, hide_index=True, width=300)
    
    with st.container(horizontal_alignment="center"):
        if period == "Year":
            if general_or_country != "General":
                data = data.loc[(data["InvoiceDate"] >= str(start_date)) & (data["InvoiceDate"] <= str(end_date)) & (data["Country"] == country_selection)]
            else:
                data = data.loc[(data["InvoiceDate"] >= str(start_date)) & (data["InvoiceDate"] <= str(end_date))]
                
            grouped_data = pd.DataFrame(data.groupby(["Year"]).agg({"TotalSales": "sum"})).reset_index()
            grouped_data["YearMonth"] = pd.to_datetime(grouped_data["Year"])      
            st.subheader(f"Sales per {period}")
            st.bar_chart(grouped_data, x="Year", y="TotalSales", x_label="Years", color="Year", sort="Year")
        elif period == "Month":            
            data["YearMonth"] = data["Year"].astype(str) + "-" + data["Month"].astype(str)
            if general_or_country != "General":
                data = data.loc[(data["InvoiceDate"] >= str(start_date)) & (data["InvoiceDate"] <= str(end_date)) & (data["Country"] == country_selection)]
            else:
                data = data.loc[(data["InvoiceDate"] >= str(start_date)) & (data["InvoiceDate"] <= str(end_date))]
                
            grouped_data = pd.DataFrame(data.groupby(["YearMonth", "Year"]).agg({"TotalSales": "sum"})).reset_index()
            grouped_data["YearMonth"] = pd.to_datetime(grouped_data["YearMonth"])                
            st.subheader(f"Sales per {period}")
            st.bar_chart(grouped_data, x="YearMonth", y="TotalSales", x_label="Months", color="Year", sort="YearMonth")
        elif period == "Day":       
            data["YearMonthDay"] = data["Year"].astype(str) + "-" + data["Month"].astype(str) + "-" + data["Day"].astype(str)
            if general_or_country != "General":
                data = data.loc[(data["InvoiceDate"] >= str(start_date)) & (data["InvoiceDate"] <= str(end_date)) & (data["Country"] == country_selection)]
            else:
                data = data.loc[(data["InvoiceDate"] >= str(start_date)) & (data["InvoiceDate"] <= str(end_date))]
            grouped_data = pd.DataFrame(data.groupby(["YearMonthDay", "Year"]).agg({"TotalSales": "sum"})).reset_index()
            grouped_data["YearMonthDay"] = pd.to_datetime(grouped_data["YearMonthDay"])
            st.subheader(f"Sales per {period}")
            st.bar_chart(grouped_data, x="YearMonthDay", y="TotalSales", x_label="Days", color="Year", sort="YearMonthDay")