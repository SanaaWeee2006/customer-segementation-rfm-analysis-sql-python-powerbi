import pandas as pd
import urllib
from sqlalchemy import create_engine
from scripts.config import (CUSTOMERS_PATH, QUALIFYING_ORDERS_PATH )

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
        qualifying_orders = pd.read_sql("SELECT * FROM cleaned_data.qualifying_orders", engine)

        # Save data into CSV files
        customers.to_csv(CUSTOMERS_PATH, index=False)
        qualifying_orders.to_csv(QUALIFYING_ORDERS_PATH, index=False)

        print("Data successfully loaded from SQL Server!")
        print("CSV files saved successfully!")

        return customers, qualifying_orders

    finally:
        engine.dispose()
    