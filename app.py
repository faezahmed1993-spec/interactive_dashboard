import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Page title
st.title("Retail Sales Analytics Dashboard")

# Load dataset
df = pd.read_csv("sales_data_sample.csv", encoding="latin1")

# Convert date column
df['ORDERDATE'] = pd.to_datetime(df['ORDERDATE'])

# Sidebar filters
st.sidebar.header("Filter Data")

country = st.sidebar.multiselect(
    "Select Country",
    df["COUNTRY"].unique(),
    default=df["COUNTRY"].unique()
)

productline = st.sidebar.multiselect(
    "Select Product Line",
    df["PRODUCTLINE"].unique(),
    default=df["PRODUCTLINE"].unique()
)

filtered_df = df[
    (df["COUNTRY"].isin(country)) &
    (df["PRODUCTLINE"].isin(productline))
]

# KPI metrics
st.subheader("Key Metrics")

col1, col2, col3 = st.columns(3)

col1.metric("Total Sales", f"${filtered_df['SALES'].sum():,.0f}")
col2.metric("Total Orders", filtered_df["ORDERNUMBER"].nunique())
col3.metric("Total Customers", filtered_df["CUSTOMERNAME"].nunique())

# Sales by Product Line
st.subheader("Sales by Product Line")

product_sales = filtered_df.groupby("PRODUCTLINE")["SALES"].sum()

fig, ax = plt.subplots()
product_sales.plot(kind="bar", ax=ax)
ax.set_ylabel("Sales")
st.pyplot(fig)

# Monthly Revenue Trend
st.subheader("Monthly Revenue Trend")

filtered_df["MONTH"] = filtered_df["ORDERDATE"].dt.month
monthly_sales = filtered_df.groupby("MONTH")["SALES"].sum()

fig2, ax2 = plt.subplots()
monthly_sales.plot(marker="o", ax=ax2)
ax2.set_ylabel("Sales")
st.pyplot(fig2)

# Sales by Country
st.subheader("Sales by Country")

country_sales = filtered_df.groupby("COUNTRY")["SALES"].sum().sort_values(ascending=False)

fig3, ax3 = plt.subplots()
sns.barplot(x=country_sales.index, y=country_sales.values, ax=ax3)
ax3.set_ylabel("Sales")
ax3.set_xlabel("Country")
ax3.set_xticklabels(ax3.get_xticklabels(), rotation=90)
st.pyplot(fig3)

# Top Customers
st.subheader("Top 10 Customers")

top_customers = (
    filtered_df.groupby("CUSTOMERNAME")["SALES"]
    .sum()
    .sort_values(ascending=False)
    .head(10)
)

st.dataframe(top_customers)