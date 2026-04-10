import streamlit as st
import pandas as pd

from db_connection import get_connection
import queries as q


st.set_page_config(
    page_title="Ecommerce Sales Analytics Dashboard",
    layout="wide"
)

st.title("Ecommerce Sales Analytics Dashboard")
st.caption("Sales performance overview")


def run_query(query, params=None):
    conn = get_connection()
    df = pd.read_sql_query(query, conn, params=params)
    conn.close()
    return df


date_bounds_df = run_query(q.DATE_BOUNDS_QUERY)

min_date = date_bounds_df.iloc[0]["min_date"]
max_date = date_bounds_df.iloc[0]["max_date"]


categories_df = run_query(q.CATEGORIES_QUERY)
category_options = ["All"] + categories_df["category"].tolist()


st.sidebar.header("Filters")

start_date = st.sidebar.date_input(
    "Start date",
    value=min_date,
    min_value=min_date,
    max_value=max_date
)

end_date = st.sidebar.date_input(
    "End date",
    value=max_date,
    min_value=min_date,
    max_value=max_date
)

selected_category = st.sidebar.radio(
    "Category",
    options=category_options
)


params = (start_date, end_date)

total_revenue = run_query(q.TOTAL_REVENUE_QUERY, params).iloc[0]["total_revenue"]
total_orders = run_query(q.TOTAL_ORDERS_QUERY, params).iloc[0]["total_orders"]
avg_order_value = run_query(q.AVG_ORDER_QUERY, params).iloc[0]["avg_order_value"]

daily_revenue_df = run_query(q.DAILY_REVENUE_QUERY, params)
orders_per_day_df = run_query(q.ORDERS_PER_DAY_QUERY, params)
top_products_df = run_query(q.TOP_PRODUCTS_QUERY, params)
category_revenue_df = run_query(q.CATEGORY_REVENUE_QUERY, params)


col1, col2, col3 = st.columns(3)

with col1:
    st.metric("Total Revenue", f"${total_revenue:,.2f}")

with col2:
    st.metric("Total Orders", f"{total_orders:,}")

with col3:
    st.metric("Average Order Value", f"${avg_order_value:,.2f}")


left_col, right_col = st.columns(2)

with left_col:
    st.subheader("Revenue by Day")
    st.line_chart(daily_revenue_df.set_index("order_date"))

with right_col:
    st.subheader("Orders per Day")
    st.bar_chart(orders_per_day_df.set_index("order_date"))


left_col, right_col = st.columns(2)

with left_col:
    st.subheader("Top 5 Products by Revenue")
    st.dataframe(top_products_df, use_container_width=True)

with right_col:
    st.subheader("Revenue by Category")
    st.dataframe(category_revenue_df, use_container_width=True)