import pandas as pd 

def process_data(data_path: str):
    """
    Get an MS Excel file (.xlsx), process it and save the processed data to a new CSV file.
    
    Args:
        data_path (str): Data path to the MS Excel file.

    Returns
        None
    """
    data = pd.read_excel(data_path)
    data["InvoiceDate"] = pd.to_datetime(data["InvoiceDate"])
    data["Day"] = data["InvoiceDate"].dt.day
    data["Month"] = data["InvoiceDate"].dt.month
    data["Year"] = data["InvoiceDate"].dt.year
    data["TotalSales"] = data["Quantity"] * data["UnitPrice"]
    data.to_csv("data_processed/Online Retail.csv")


def get_sales_per_period(data: pd.DataFrame, start_date: str, end_date: str, period: str = "day", country: str = "General") -> pd.DataFrame:
    """
    Get the sales per a specific period (day, month, or year) within a given date range.

    Args:
        data (pd.DataFrame): The processed data.
        start_date (str): Start date in 'YYYY-MM-DD' format.
        end_date (str): End date in 'YYYY-MM-DD' format.
        period (str): The time period to group the sales by ('day', 'month', or 'year').

    Returns:
        pd.DataFrame: A DataFrame with the total sales per the specified period within the given date range.
    """
    if country == "General":
        query = data.loc[(data["InvoiceDate"] >= start_date) & (data["InvoiceDate"] <= end_date)]
    else:
        query = data.loc[(data["InvoiceDate"] >= start_date) & (data["InvoiceDate"] <= end_date) & (data["Country"] == country)]

    if period == "day":
        
        sales_per_date = query.groupby(["Year", "Month", "Day"]).agg({"TotalSales": "sum"}).rename(columns={"TotalSales": "Total Sales"}).reset_index()

    elif period == "month":
        sales_per_date = query.groupby(["Year", "Month"]).agg({"TotalSales": "sum"}).rename(columns={"TotalSales": "Total Sales"}).reset_index()
        
    elif period == "year":
        sales_per_date = query.groupby(["Year"]).agg({"TotalSales": "sum"}).rename(columns={"TotalSales": "Total Sales"}).reset_index()

    return sales_per_date, query

def best_sellers(data: pd.DataFrame, start_date: str, end_date: str, country: str = "General"):
    if country != "General":
        query_best_sellers = data.loc[(data["Country"] == country) & (data["InvoiceDate"] >= start_date) & (data["InvoiceDate"] <= end_date)]
        top_products = query_best_sellers.groupby(["StockCode"]).agg({"TotalSales": "sum"}).sort_values(by="TotalSales", ascending=False).rename(columns={"TotalSales": "Total Sales"}).reset_index().head(10)
    else:
        query_best_sellers = data.loc[(data["InvoiceDate"] >= start_date) & (data["InvoiceDate"] <= end_date)]
        top_products = query_best_sellers.groupby(["StockCode"]).agg({"TotalSales": "sum"}).sort_values(by="TotalSales", ascending=False).rename(columns={"TotalSales": "Total Sales"}).reset_index().head(10)
    return top_products