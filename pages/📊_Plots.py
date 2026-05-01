import streamlit as st
import pandas as pd
import plotly.express as px
from tools.query_functions import get_filtered_data

st.set_page_config(page_title="Plots",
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

    query = get_filtered_data(data, start_date=str(start_date), end_date=str(end_date), country=(country_selection if general_or_country != "General" else "General"))

 # Conditionals for plotting
    if period == "Year":
        sign = "Year"
        grouped_data_sales = pd.DataFrame(query.groupby(["Year"]).agg({"TotalSales": "sum"})).reset_index().rename(columns={"TotalSales": "Total Sales"})
        grouped_data_quantities = pd.DataFrame(query.groupby(["Year"]).agg({"Quantity": "sum"})).reset_index()
        
    elif period == "Month":
        sign = "YearMonth"            
        query[sign] = query["Year"].astype(str) + "-" + query["Month"].astype(str)
            
        grouped_data_sales = pd.DataFrame(query.groupby([sign, "Year"]).agg({"TotalSales": "sum"})).reset_index().rename(columns={"TotalSales": "Total Sales"})
        grouped_data_sales[sign] = pd.to_datetime(grouped_data_sales[sign])
        grouped_data_quantities = pd.DataFrame(query.groupby(["YearMonth", "Year"]).agg({"Quantity": "sum"})).reset_index()
        grouped_data_quantities[sign] = pd.to_datetime(grouped_data_quantities[sign])

    elif period == "Day":
        sign = "YearMonthDay"        
        query[sign] = query["Year"].astype(str) + "-" + query["Month"].astype(str) + "-" + query["Day"].astype(str)
        
        grouped_data_sales = pd.DataFrame(query.groupby([sign, "Year"]).agg({"TotalSales": "sum"})).reset_index().rename(columns={"TotalSales": "Total Sales"})
        grouped_data_sales[sign] = pd.to_datetime(grouped_data_sales[sign])
        
        grouped_data_quantities = pd.DataFrame(query.groupby([sign, "Year"]).agg({"Quantity": "sum"})).reset_index()
        grouped_data_quantities[sign] = pd.to_datetime(grouped_data_quantities[sign])

# Report Structure
with st.container():
    st.title("Plots")
    
    # Defining plotting
    bar_1 = px.bar(data_frame=grouped_data_sales, x=sign, y="Total Sales", labels={sign: period}, color="Year", title=f"Total Sales per {period}")
    bar_1.update_layout(
        title=dict(
            font=dict(size=26, family="Arial")
        )
    )
    bar_2 = px.bar(data_frame=grouped_data_quantities, x=sign, y="Quantity", labels={sign: period}, color="Year", title=f"Quantities sold per {period}")
    bar_2.update_layout(
        title=dict(
            font=dict(size=26, family="Arial")
        )
    )
    hist_1 = px.histogram(
        grouped_data_sales, 
        x="Total Sales", 
        color_discrete_sequence=["darkblue","white"],
        title="Distribution of Total Sales",
        color="Year"
        )
    hist_1.update_layout(
        title=dict(
        font=dict(size=26, family="Arial")
    ),
    )
    hist_1.update_traces(
        marker_line_color="black",
        marker_line_width=1.5
    )
    
    hist_2 = px.histogram(
        grouped_data_quantities, 
        x="Quantity",
        color_discrete_sequence=["darkblue", "white"],
        title="Distribution of Quantity Sold",
        color="Year"
        )
    hist_2.update_traces(
        marker_line_color="black",
        marker_line_width=1.5
    )
    hist_2.update_layout(
        title=dict(
        font=dict(size=26, family="Arial")
    ),
    )

    # Plotting the charts
    with st.container(horizontal_alignment="distribute", width="stretch"):
        st.plotly_chart(bar_1)
        st.plotly_chart(bar_2)
        st.plotly_chart(hist_1)
        st.plotly_chart(hist_2)