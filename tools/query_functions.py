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

def get_filtered_data(data: pd.DataFrame, start_date: str, end_date: str, country: str = "General") -> pd.DataFrame:
    if country == "General":
        query = data.loc[(data["InvoiceDate"] >= start_date) & (data["InvoiceDate"] <= end_date)]
    else:
        query = data.loc[(data["InvoiceDate"] >= start_date) & (data["InvoiceDate"] <= end_date) & (data["Country"] == country)]

    return query

def get_sales_per_period(query: pd.DataFrame, period: str = "day") -> pd.DataFrame:
    """
    Get sales data per specified time period.

    Args:
        query (pd.DataFrame): The processed DataFrame to be queried.
        period (str): Time period for which sales data needs to be calculated. Options are 'day', 'month', or 'year'.

    Returns:
        pd.DataFrame: Sales data grouped by the specified time period.
    """
    if period == "day":
        
        sales_per_date = query.groupby(["Year", "Month", "Day"]).agg({"TotalSales": "sum"}).rename(columns={"TotalSales": "Total Sales"}).reset_index()

    elif period == "month":
        sales_per_date = query.groupby(["Year", "Month"]).agg({"TotalSales": "sum"}).rename(columns={"TotalSales": "Total Sales"}).reset_index()
        
    elif period == "year":
        sales_per_date = query.groupby(["Year"]).agg({"TotalSales": "sum"}).rename(columns={"TotalSales": "Total Sales"}).reset_index()

    return sales_per_date

def top_10(data: pd.DataFrame, field: str) -> pd.DataFrame:
    """
    Get the top selling products from the data.

    Args:
        data (pd.DataFrame): The processed DataFrame to be queried.

    Returns:
        pd.DataFrame: Data with top selling products sorted by total sales.
    """
    top_ten = data.groupby([field]).agg({"TotalSales": "sum"}).sort_values(by="TotalSales", ascending=False).rename(columns={"TotalSales": "Total Sales"}).reset_index().head(10)
    return top_ten