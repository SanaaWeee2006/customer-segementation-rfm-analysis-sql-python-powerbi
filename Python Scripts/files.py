import pandas as pd
import urllib
from sqlalchemy import create_engine
from scripts.config import (CUSTOMERS_PATH, QUALIFYING_ORDERS_PATH, PRODUCTS_PATH, ORDERS_PATH, ORDER_ITEMS_PATH )

def load_from_sql_server() -> tuple[pd.DataFrame, pd.DataFrame]:

    # SQL Server connection parameters
    params = urllib.parse.quote_plus(
        'DRIVER={ODBC Driver 17 for SQL Server};'
        'SERVER=localhost\\SQLEXPRESS;'
        'DATABASE=segmentation_rfmDB;'
        'Trusted_Connection=yes;'
    )

    # Create SQLAlchemy engine
    engine = create_engine(f"mssql+pyodbc:///?odbc_connect={params}")

    try:
        # Load data from SQL Server
        customers = pd.read_sql("SELECT * FROM cleaned_data.customers", engine)
        products = pd.read_sql("SELECT * FROM cleaned_data.products", engine)
        orders = pd.read_sql("SELECT * FROM cleaned_data.orders", engine)
        order_items = pd.read_sql("SELECT * FROM cleaned_data.order_items", engine)
        
        qualifying_orders = pd.read_sql("SELECT * FROM cleaned_data.qualifying_orders", engine)

        # Save data into CSV files
        customers.to_csv(CUSTOMERS_PATH, index=False)
        products.to_csv(PRODUCTS_PATH, index=False)
        orders.to_csv(ORDERS_PATH, index=False)
        order_items.to_csv(ORDER_ITEMS_PATH, index=False)
        
        qualifying_orders.to_csv(QUALIFYING_ORDERS_PATH, index=False)

        print("Data successfully loaded from SQL Server!")
        print("CSV files saved successfully!")

        return customers, qualifying_orders

    finally:
        engine.dispose()
    
