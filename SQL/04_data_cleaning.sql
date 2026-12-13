/*
===========================================================
                         customers
===========================================================
*/

INSERT INTO cleaned_data.customers (customer_id, signup_date, state, acquisition_channel)
SELECT 
    customer_id,
    signup_date,
    TRIM(state) AS state,
    TRIM(acquisition_channel) AS acquisition_channel
FROM raw_data.customers;

/*
===========================================================
                         products
===========================================================
*/

INSERT INTO cleaned_data.products (product_id, product_name, category, list_price, unit_cost)
SELECT 
    product_id,
    TRIM(product_name),
    TRIM(category),
    list_price,
    unit_cost
FROM raw_data.products
WHERE list_price >= 0 AND unit_cost >= 0

/*
===========================================================
                         orders
===========================================================
*/

WITH dup AS (
SELECT *, 
    ROW_NUMBER() OVER(PARTITION BY order_id ORDER BY order_id ASC) rnk
FROM raw_data.orders
)
INSERT INTO cleaned_data.orders (order_id, customer_id, order_date, order_status, payment_method, discount_code, shipping_fee)           
SELECT order_id, customer_id, 
        order_date, order_status, 
        payment_method, discount_code, shipping_fee
FROM dup 
WHERE rnk = 1;

/*
===========================================================
                         order_items
===========================================================
*/

INSERT INTO cleaned_data.order_items (order_id, product_id, quantity, unit_price, discount_amount)
SELECT 
    o.order_id,
    o.product_id,
    o.quantity,

    CASE WHEN o.unit_price IS NULL THEN p.list_price * o.quantity
        ELSE o.unit_price
    END AS unit_price,

    o.discount_amount
FROM raw_data.order_items o
LEFT JOIN cleaned_data.products p
    ON o.product_id = p.product_id;


/*
================================================================================
                      verification 
================================================================================
*/

SELECT COUNT(*) AS raw_cust FROM raw_data.customers;
SELECT COUNT(*) AS clean_cust FROM cleaned_data.customers;

SELECT COUNT(*) AS raw_prd FROM raw_data.products;
SELECT COUNT(*) AS clean_prd FROM cleaned_data.products;

SELECT COUNT(*) AS raw_ord FROM raw_data.orders;
SELECT COUNT(*) AS clean_ord FROM cleaned_data.orders;

SELECT COUNT(*) AS raw_oi FROM raw_data.order_items;
SELECT COUNT(*) AS clean_oi FROM cleaned_data.order_items;