
# Reusable SQL queries for Cart2Insights

ORDERS_QUERY = """
    SELECT order_id, customer_id, order_status,
    order_purchase_timestamp,
    order_delivered_customer_date,
    order_estimated_delivery_date
    FROM orders
"""

ITEMS_QUERY = """
    SELECT order_id, product_id, seller_id, price, freight_value
    FROM order_items
"""

CUSTOMERS_QUERY = """
    SELECT customer_id, customer_unique_id, customer_city, customer_state
    FROM customers
"""

PRODUCTS_QUERY = """
    SELECT p.product_id,
    COALESCE(t.product_category_name_english,
    p.product_category_name, 'Unknown') AS category
    FROM products p
    LEFT JOIN category_translation t
    ON p.product_category_name = t.product_category_name
"""

SELLERS_QUERY = """
    SELECT seller_id, seller_city, seller_state
    FROM sellers
"""

PAYMENTS_QUERY = """
    SELECT order_id, payment_type, payment_value
    FROM payments
"""

REVIEWS_QUERY = """
    SELECT order_id, review_score
    FROM reviews
"""
