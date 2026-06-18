import streamlit as st
import pandas as pd
from sqlalchemy import create_engine
import plotly.express as px
from streamlit_autorefresh import st_autorefresh

engine = create_engine(
    "postgresql://postgres:Password@localhost:5432/analytics_db"
)

df = pd.read_sql("SELECT * FROM sales", engine)
st.sidebar.header("Filters")

st.sidebar.header("Filters")

category = st.sidebar.selectbox(
    "Category",
    ["All"] + list(df["category"].unique())
)

state = st.sidebar.selectbox(
    "State",
    ["All"] + list(df["state"].unique())
)

if category != "All":
    df = df[df["category"] == category]

if state != "All":
    df = df[df["state"] == state]

    # Date Filter

df["date"] = pd.to_datetime(df["date"])

start_date = st.sidebar.date_input(
    "Start Date",
    df["date"].min()
)

end_date = st.sidebar.date_input(
    "End Date",
    df["date"].max()
)

df = df[
    (df["date"] >= pd.to_datetime(start_date))
    &
    (df["date"] <= pd.to_datetime(end_date))
]

st.title("📊 Real-Time Analytics Dashboard")
st_autorefresh(interval=5000)

# KPI Metrics
revenue = (df["quantity"] * df["price"]).sum()
orders = len(df)

col1, col2 = st.columns(2)

with col1:
    st.metric("Total Revenue", f"₹{revenue:,.0f}")

with col2:
    st.metric("Total Orders", orders)

# Revenue Column
df["revenue"] = df["quantity"] * df["price"]

# Revenue by Category
category_sales = (
    df.groupby("category")["revenue"]
      .sum()
      .reset_index()
)

fig = px.bar(
    category_sales,
    x="category",
    y="revenue",
    title="Revenue by Category"
)

st.plotly_chart(fig)

# Daily Revenue Trend
daily_sales = (
    df.groupby("date")["revenue"]
      .sum()
      .reset_index()
)

fig2 = px.line(
    daily_sales,
    x="date",
    y="revenue",
    title="Daily Revenue Trend",
    markers=True
)

st.plotly_chart(fig2)
# Top Products Analysis

product_sales = (
    df.groupby("product")["revenue"]
      .sum()
      .reset_index()
      .sort_values(by="revenue", ascending=False)
)

fig3 = px.bar(
    product_sales,
    x="product",
    y="revenue",
    title="Top Products by Revenue"
)

st.plotly_chart(fig3)

# State-wise Revenue
state_sales = (
    df.groupby("state")["revenue"]
      .sum()
      .reset_index()
)

fig4 = px.bar(
    state_sales,
    x="state",
    y="revenue",
    title="State-wise Revenue"
)

st.plotly_chart(fig4)

# Top Customers

customer_sales = (
    df.groupby("customer_name")["revenue"]
      .sum()
      .reset_index()
      .sort_values(by="revenue", ascending=False)
      .head(10)
)

fig5 = px.bar(
    customer_sales,
    x="customer_name",
    y="revenue",
    title="Top 10 Customers"
)

st.plotly_chart(fig5)
# Show Data
st.subheader("Sales Data")
st.dataframe(df)