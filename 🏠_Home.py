import streamlit as st
import pandas as pd

data = pd.read_csv("data_processed/Online Retail.csv")

st.set_page_config(
    page_title="Home",
    page_icon="🏠",
)
with st.container():
    st.title("Welcome to Online Retail Analytics Dashboard!")
    st.text("This platform is designed to help users analyze and visualize sales data from an online retail store. Utilizing powerful tools like Streamlit, Pandas, and Plotly, you can gain deep insights into your sales trends, best-selling products, and overall performance.")

    st.markdown(
        """
        1. ### Sales Analytics:
            - **Period Selection**: Choose a specific time period (Day, Month, Year) to analyze your sales data.
            - **Country Filtering**: Filter sales data by country or view general sales across all regions.
            - **Metrics Overview**: View key metrics such as total sales, average sales per period, quantities sold, and sales per item.

        2. ### Data Visualization:
            - Interactive Plots: Use interactive bar charts and histograms to visualize your sales data over time.
            - Customizable Charts: Adjust the start and end dates to focus on specific periods of interest.
            - Insightful Dashboards: Gain a clear understanding of your sales trends with comprehensive visualizations.

        3. ### User-Friendly Interface:
            - Intuitive Navigation: Easily access different analytics sections through an organized menu.
            - Sidebar Filters: Quickly apply filters to customize your data views without navigating away from the main page.
        
        4. ### Seamless Integration:
            - Streamlit Framework: Built using Streamlit, the platform offers a dynamic and responsive user experience.
            - Pandas for Data Manipulation: Leverage Pandas' robust data processing capabilities to handle and analyze your sales data efficiently.
            - Plotly for Visualization: Enjoy interactive and visually appealing charts that enhance data comprehension.

        Whether you're a business owner looking to optimize sales strategies or an analyst aiming to uncover trends, this dashboard provides the tools you need to make informed decisions. Start exploring today and take control of your online retail analytics!
        """)
