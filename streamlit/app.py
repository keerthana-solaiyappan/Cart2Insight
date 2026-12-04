
import streamlit as st
import pandas as pd
import plotly.express as px

from database import get_connection
from queries import (
    ORDERS_QUERY,
    ITEMS_QUERY,
    CUSTOMERS_QUERY,
    PRODUCTS_QUERY,
    SELLERS_QUERY,
    PAYMENTS_QUERY,
    REVIEWS_QUERY
)
from utils import convert_datetime_columns, format_currency


# Page configuration
st.set_page_config(
    page_title="Cart2Insights",
    page_icon="🛒",
    layout="wide"
)

st.title("🛒 Cart2Insights")
st.subheader("E-Commerce Business Analytics Dashboard")


# Database connection inputs
st.sidebar.header("Database Connection")

host = st.sidebar.text_input("Host", "localhost")
user = st.sidebar.text_input("Username", "root")
password = st.sidebar.text_input(
    "MySQL Password",
    type="password"
)
database = st.sidebar.text_input("Database", "cart2insights")


# Reusable data loading function
@st.cache_data(ttl=300)
def load_data(query, host, user, password, database):

    conn = get_connection(
        host,
        user,
        password,
        database
    )

    try:
        return pd.read_sql(query, conn)

    finally:
        conn.close()


if not password:
    st.info(
        "Enter your MySQL password in the sidebar "
        "to open the dashboard."
    )
    st.stop()


try:

    # Load database tables using reusable SQL queries
    orders = load_data(
        ORDERS_QUERY, host, user, password, database
    )

    items = load_data(
        ITEMS_QUERY, host, user, password, database
    )

    customers = load_data(
        CUSTOMERS_QUERY, host, user, password, database
    )

    products = load_data(
        PRODUCTS_QUERY, host, user, password, database
    )

    sellers = load_data(
        SELLERS_QUERY, host, user, password, database
    )

    payments = load_data(
        PAYMENTS_QUERY, host, user, password, database
    )

    reviews = load_data(
        REVIEWS_QUERY, host, user, password, database
    )


    # Data preparation
    orders = convert_datetime_columns(
        orders,
        [
            "order_purchase_timestamp",
            "order_delivered_customer_date",
            "order_estimated_delivery_date"
        ]
    )

    items["price"] = pd.to_numeric(
        items["price"], errors="coerce"
    )

    items["freight_value"] = pd.to_numeric(
        items["freight_value"], errors="coerce"
    )

    items = items.merge(
        products,
        on="product_id",
        how="left"
    )


    # Sidebar navigation
    page = st.sidebar.radio(
        "Dashboard Navigation",
        [
            "Business Overview",
            "Sales Analysis",
            "Customer Analysis",
            "Seller & Product Analysis",
            "Delivery Analysis",
            "Customer Experience"
        ]
    )


    # BUSINESS OVERVIEW
    if page == "Business Overview":

        st.header("Business Overview")

        c1, c2, c3, c4 = st.columns(4)

        c1.metric(
            "Total Orders",
            f"{orders['order_id'].nunique():,}"
        )

        c2.metric(
            "Total Customers",
            f"{customers['customer_unique_id'].nunique():,}"
        )

        c3.metric(
            "Product Sales",
            format_currency(items["price"].sum())
        )

        c4.metric(
            "Total Sellers",
            f"{sellers['seller_id'].nunique():,}"
        )

        st.caption(
            "Product sales are calculated using item price only; "
            "freight charges are excluded."
        )

        status = orders["order_status"].value_counts().reset_index()
        status.columns = ["Order Status", "Count"]

        st.plotly_chart(
            px.pie(
                status,
                names="Order Status",
                values="Count",
                title="Order Status Distribution"
            ),
            use_container_width=True
        )

        monthly = orders.dropna(
            subset=["order_purchase_timestamp"]
        ).copy()

        monthly["Month"] = (
            monthly["order_purchase_timestamp"]
            .dt.to_period("M")
            .astype(str)
        )

        monthly = (
            monthly.groupby("Month")["order_id"]
            .nunique()
            .reset_index()
        )

        monthly.columns = ["Month", "Orders"]

        st.plotly_chart(
            px.line(
                monthly,
                x="Month",
                y="Orders",
                title="Monthly Order Trend",
                markers=True
            ),
            use_container_width=True
        )


    # SALES ANALYSIS
    elif page == "Sales Analysis":

        st.header("Sales Analysis")

        c1, c2 = st.columns(2)

        c1.metric(
            "Product Sales",
            format_currency(items["price"].sum())
        )

        c2.metric(
            "Average Item Price",
            format_currency(items["price"].mean())
        )

        monthly = orders[
            ["order_id", "order_purchase_timestamp"]
        ].merge(
            items.groupby(
                "order_id",
                as_index=False
            )["price"].sum(),
            on="order_id",
            how="left"
        )

        monthly["Month"] = (
            monthly["order_purchase_timestamp"]
            .dt.to_period("M")
            .astype(str)
        )

        trend = (
            monthly.groupby("Month")["price"]
            .sum()
            .reset_index()
        )

        st.plotly_chart(
            px.line(
                trend,
                x="Month",
                y="price",
                title="Monthly Product Sales",
                markers=True
            ),
            use_container_width=True
        )

        category_sales = (
            items.groupby("category")["price"]
            .sum()
            .nlargest(10)
            .reset_index()
        )

        st.plotly_chart(
            px.bar(
                category_sales,
                x="price",
                y="category",
                orientation="h",
                title="Top 10 Categories by Product Sales"
            ),
            use_container_width=True
        )


    # CUSTOMER ANALYSIS
    elif page == "Customer Analysis":

        st.header("Customer Analysis")

        customer_orders = orders.merge(
            customers[
                ["customer_id", "customer_unique_id"]
            ],
            on="customer_id",
            how="left"
        )

        counts = customer_orders.groupby(
            "customer_unique_id"
        )["order_id"].nunique()

        repeat_count = int((counts > 1).sum())
        total_customers = int(counts.shape[0])

        c1, c2, c3 = st.columns(3)

        c1.metric(
            "Unique Customers",
            f"{total_customers:,}"
        )

        c2.metric(
            "Repeat Customers",
            f"{repeat_count:,}"
        )

        c3.metric(
            "Repeat Customer Rate",
            f"{repeat_count / total_customers * 100:.2f}%"
            if total_customers else "0%"
        )

        customer_orders["Customer Type"] = (
            customer_orders["customer_unique_id"]
            .map(
                lambda x: (
                    "Repeat" if counts.get(x, 0) > 1
                    else "One-time"
                )
            )
        )

        customer_type = (
            customer_orders.drop_duplicates(
                "customer_unique_id"
            )["Customer Type"]
            .value_counts()
            .reset_index()
        )

        customer_type.columns = [
            "Customer Type",
            "Customers"
        ]

        st.plotly_chart(
            px.pie(
                customer_type,
                names="Customer Type",
                values="Customers",
                title="Customer Type Distribution"
            ),
            use_container_width=True
        )

        st.write("Most frequent customer locations")

        st.dataframe(
            customers["customer_state"]
            .value_counts()
            .head(10)
            .reset_index(),
            use_container_width=True
        )


    # SELLER AND PRODUCT ANALYSIS
    elif page == "Seller & Product Analysis":

        st.header("Seller & Product Analysis")

        seller_sales = items.groupby(
            "seller_id"
        ).agg(
            Product_Sales=("price", "sum"),
            Order_Count=("order_id", "nunique")
        ).reset_index()

        c1, c2 = st.columns(2)

        c1.metric(
            "Total Sellers",
            f"{seller_sales['seller_id'].nunique():,}"
        )

        c2.metric(
            "Average Sales per Seller",
            format_currency(
                seller_sales["Product_Sales"].mean()
            )
        )

        top_sellers = seller_sales.nlargest(
            10,
            "Product_Sales"
        )

        st.plotly_chart(
            px.bar(
                top_sellers,
                x="seller_id",
                y="Product_Sales",
                title="Top 10 Sellers by Product Sales"
            ),
            use_container_width=True
        )

        top_categories = (
            items.groupby("category")["product_id"]
            .nunique()
            .nlargest(10)
            .reset_index()
        )

        st.plotly_chart(
            px.bar(
                top_categories,
                x="category",
                y="product_id",
                title="Top 10 Categories by Number of Products"
            ),
            use_container_width=True
        )


    # DELIVERY ANALYSIS
    elif page == "Delivery Analysis":

        st.header("Delivery Analysis")

        delivery = orders.dropna(
            subset=[
                "order_delivered_customer_date",
                "order_purchase_timestamp",
                "order_estimated_delivery_date"
            ]
        ).copy()

        delivery["Delivery Days"] = (
            delivery["order_delivered_customer_date"]
            - delivery["order_purchase_timestamp"]
        ).dt.total_seconds() / 86400

        delivery["Delay Days"] = (
            delivery["order_delivered_customer_date"]
            - delivery["order_estimated_delivery_date"]
        ).dt.total_seconds() / 86400

        delayed = int(
            (delivery["Delay Days"] > 0).sum()
        )

        on_time = int(
            (delivery["Delay Days"] <= 0).sum()
        )

        c1, c2, c3 = st.columns(3)

        c1.metric(
            "Average Delivery Days",
            f"{delivery['Delivery Days'].mean():.2f}"
        )

        c2.metric(
            "Delayed Orders",
            f"{delayed:,}"
        )

        c3.metric(
            "On-time / Early Orders",
            f"{on_time:,}"
        )

        st.plotly_chart(
            px.histogram(
                delivery,
                x="Delivery Days",
                title="Delivery Duration Distribution"
            ),
            use_container_width=True
        )

        st.plotly_chart(
            px.histogram(
                delivery,
                x="Delay Days",
                title="Delivery Delay Distribution"
            ),
            use_container_width=True
        )


    # CUSTOMER EXPERIENCE
    elif page == "Customer Experience":

        st.header("Customer Experience")

        score = (
            reviews["review_score"]
            .value_counts()
            .sort_index()
            .reset_index()
        )

        score.columns = [
            "Review Score",
            "Review Count"
        ]

        c1, c2 = st.columns(2)

        c1.metric(
            "Total Reviews",
            f"{reviews['order_id'].count():,}"
        )

        c2.metric(
            "Average Review Score",
            f"{reviews['review_score'].mean():.2f} / 5"
        )

        st.plotly_chart(
            px.bar(
                score,
                x="Review Score",
                y="Review Count",
                title="Review Score Distribution"
            ),
            use_container_width=True
        )

        review_delivery = reviews.merge(
            orders[
                [
                    "order_id",
                    "order_delivered_customer_date",
                    "order_estimated_delivery_date"
                ]
            ],
            on="order_id",
            how="inner"
        ).dropna()

        review_delivery["Delivery Status"] = (
            review_delivery["order_delivered_customer_date"]
            > review_delivery["order_estimated_delivery_date"]
        ).map(
            {
                True: "Delayed",
                False: "On-time / Early"
            }
        )

        avg_review = review_delivery.groupby(
            "Delivery Status"
        )["review_score"].mean().reset_index()

        st.plotly_chart(
            px.bar(
                avg_review,
                x="Delivery Status",
                y="review_score",
                title="Average Review Score by Delivery Status"
            ),
            use_container_width=True
        )


    st.success("Dashboard data loaded successfully.")


except Exception as e:

    st.error(
        "Unable to connect to MySQL or load dashboard data."
    )

    st.exception(e)
