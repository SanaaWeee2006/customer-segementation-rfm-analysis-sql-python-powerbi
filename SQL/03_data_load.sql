/*
===============================================================================
            Loading data into the database
===============================================================================
*/


CREATE OR ALTER PROCEDURE raw_data.data_load AS
BEGIN

	PRINT '>> Truncating Table: raw_data.customers';
	TRUNCATE TABLE raw_data.customers;

	PRINT '>> Inserting Data Into: raw_data.customers';
    BULK INSERT raw_data.customers
    FROM 'C:\SQLData\Customer Segmentation & RFM Analysis\datasets\customers.csv'
    WITH (
	    FORMAT = 'CSV',
        FIRSTROW = 2,
        FIELDTERMINATOR = ',',
        ROWTERMINATOR = '0x0a',
        KEEPNULLS
    );

    PRINT '>> Truncating Table: raw_data.products';
	TRUNCATE TABLE raw_data.products;

	PRINT '>> Inserting Data Into: raw_data.products';
    BULK INSERT raw_data.products
    FROM 'C:\SQLData\Customer Segmentation & RFM Analysis\datasets\products.csv'
    WITH (
	    FORMAT = 'CSV',
        FIRSTROW = 2,
        FIELDTERMINATOR = ',',
        ROWTERMINATOR = '0x0a',
        KEEPNULLS
    );

    PRINT '>> Truncating Table: raw_data.orders';
	TRUNCATE TABLE raw_data.orders;

	PRINT '>> Inserting Data Into: raw_data.orders';
    BULK INSERT raw_data.orders
    FROM 'C:\SQLData\Customer Segmentation & RFM Analysis\datasets\orders.csv'
    WITH (
	    FORMAT = 'CSV',
        FIRSTROW = 2,
        FIELDTERMINATOR = ',',
        ROWTERMINATOR = '0x0a',
        KEEPNULLS
    );

    PRINT '>> Truncating Table: raw_data.order_items';
	TRUNCATE TABLE raw_data.order_items;

	PRINT '>> Inserting Data Into: raw_data.order_items';
    BULK INSERT raw_data.order_items
    FROM 'C:\SQLData\Customer Segmentation & RFM Analysis\datasets\order_items.csv'
    WITH (
	    FORMAT = 'CSV',
        FIRSTROW = 2,
        FIELDTERMINATOR = ',',
        ROWTERMINATOR = '0x0a',
        KEEPNULLS
    );
END

