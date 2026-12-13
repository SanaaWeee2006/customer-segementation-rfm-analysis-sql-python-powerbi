
-- 1: Filter completed orders
-- 2: Join orders with order_items
-- 3: Calculate line-level net revenue
-- 4: Aggregate revenue at order level


INSERT INTO cleaned_data.qualifying_orders (order_id, customer_id, order_date, shipping_fee, line_net_revenue, order_total) 
SELECT
    o.order_id,
    o.customer_id,
    o.order_date,

    COALESCE(o.shipping_fee, 0) AS shipping_fee,
     
    SUM( (COALESCE(oi.quantity, 0) * COALESCE(oi.unit_price, 0)) - COALESCE(oi.discount_amount, 0) ) AS line_net_revenue,   -- line_net_revenue = (quantity * unit_price) - discount_amount

    SUM( (COALESCE(oi.quantity, 0) * COALESCE(oi.unit_price, 0)) - COALESCE(oi.discount_amount, 0) ) + COALESCE(o.shipping_fee, 0) AS order_total -- order_total = line_net_revenue + shipping_fee

FROM raw_data.orders o
LEFT JOIN raw_data.order_items oi
    ON o.order_id = oi.order_id
WHERE LOWER(o.order_status) = 'completed'
GROUP BY
    o.order_id,
    o.customer_id,
    o.order_date,
    o.shipping_fee;

