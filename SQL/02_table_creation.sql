/*
==============================================================================================
                                 Store Data in the Database
==============================================================================================
This script creates tables in the 'raw_data' schema for storing raw data and in the 
'cleaned_data' schema for cleaned data, dropping existing tables if they already exist.
==============================================================================================
*/

IF OBJECT_ID('raw_data.customers', 'U') IS NOT NULL
    DROP TABLE raw_data.customers;
GO

CREATE TABLE raw_data.customers(
    customer_id          INT,
    signup_date          DATETIME,
    state                VARCHAR(50),
    acquisition_channel  VARCHAR(100),
);
GO

IF OBJECT_ID('raw_data.products', 'U') IS NOT NULL
    DROP TABLE raw_data.products;
GO

CREATE TABLE raw_data.products(
    product_id           INT,
    product_name         VARCHAR(100),
    category             VARCHAR(100),
    list_price           DECIMAL(12,2),
    unit_cost            DECIMAL(12,2)
);
GO

IF OBJECT_ID('raw_data.orders', 'U') IS NOT NULL
    DROP TABLE raw_data.orders;
GO

CREATE TABLE raw_data.orders (
    order_id                INT,
    customer_id             INT,
    order_date              DATETIME,
    order_status            VARCHAR(100),
    payment_method          VARCHAR(100),
    discount_code           NVARCHAR(100),
    shipping_fee            DECIMAL(12,2)
);
GO

IF OBJECT_ID('raw_data.order_items', 'U') IS NOT NULL
    DROP TABLE raw_data.order_items;
GO

CREATE TABLE raw_data.order_items (
    order_id                 INT,
    product_id               INT,
    quantity                 DECIMAL(10,2),
    unit_price               DECIMAL(12,2),
    discount_amount          DECIMAL(10,2)
);
GO


/*
==============================================================================================
                                 Store clean data in the Database
==============================================================================================
*/

IF OBJECT_ID('cleaned_data.customers', 'U') IS NOT NULL
    DROP TABLE cleaned_data.customers;
GO

CREATE TABLE cleaned_data.customers(
    customer_id          INT              PRIMARY KEY,
    signup_date          DATETIME,
    state                VARCHAR(50),
    acquisition_channel  VARCHAR(100),
);
GO

IF OBJECT_ID('cleaned_data.products', 'U') IS NOT NULL
    DROP TABLE cleaned_data.products;
GO

CREATE TABLE cleaned_data.products(
    product_id           INT             PRIMARY KEY,
    product_name         VARCHAR(100),
    category             VARCHAR(100),
    list_price           DECIMAL(12,2),
    unit_cost            DECIMAL(12,2)
);
GO

IF OBJECT_ID('cleaned_data.orders', 'U') IS NOT NULL
    DROP TABLE cleaned_data.orders;
GO

CREATE TABLE cleaned_data.orders (
    order_id                INT          PRIMARY KEY,
    customer_id             INT,
    order_date              DATETIME,
    order_status            VARCHAR(100),
    payment_method          VARCHAR(100),
    discount_code           NVARCHAR(100),
    shipping_fee            DECIMAL(12,2)
);
GO

IF OBJECT_ID('cleaned_data.order_items', 'U') IS NOT NULL
    DROP TABLE cleaned_data.order_items;
GO

CREATE TABLE cleaned_data.order_items (
    order_id                 INT,
    product_id               INT,
    quantity                 DECIMAL(10,2),
    unit_price               DECIMAL(12,2),
    discount_amount          DECIMAL(10,2)
);
GO

IF OBJECT_ID('cleaned_data.qualifying_orders', 'U') IS NOT NULL
    DROP TABLE cleaned_data.qualifying_orders;
GO

CREATE TABLE cleaned_data.qualifying_orders (
    order_id               INT             PRIMARY KEY, 
    customer_id            INT,
    order_date             DATETIME,
    shipping_fee           DECIMAL(10,2),
    line_net_revenue       DECIMAL(10,4),
    order_total            DECIMAL(10,4)
)