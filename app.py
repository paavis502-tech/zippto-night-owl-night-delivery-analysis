import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(
  page_title="Zippto Night Owl Dashboard",
  page_icon="🌙",
  layout="wide"
)
st.title("🌙 Zippto Night Owl")
st.subheader("Night Delivery Performance Dashboard")

st.write(
    "Explore delivered orders since the launch of Zippto's "
    "midnight-to-4 AM service."
)
uploaded_file = st.file_uploader(
  "Upload zippto_dashboard_data.csv",
  type=["csv"]
)
if uploaded_file is None:
  st.info("Upload zippto_dashboard_data.csv to open the dashboard.")
  st.stop()

df = pd.read_csv(uploaded_file)

#sidebar filters
st.sidebar.header("Dashboard Filters")

cities = sorted(df["clean_city"].dropna().unique())
selected_cities = st.sidebar.multiselect(
  "City",
  cities,
  default=cities
)
weeks = sorted(df["week"].dropna().unique())
selected_weeks = st.sidebar.multiselect(
  "Week",
  weeks,
  default=weeks
)

hour_range = st.sidebar.slider(
  "Order hour",
  min_value = 0,
  max_value = 23,
  value = (0, 23)
)

groups = sorted(df["experiment_group"].dropna().unique())
selected_groups = st.sidebar.multiselect(
  "Experiment group",
  groups,
  default=groups
)

filtered = df[
 (df["clean_city"].isin(selected_cities))
 & (df["week"].isin(selected_weeks))
 & (df["hour"].between(hour_range[0], hour_range[1]))
]

if selected_groups:
  filtered = filtered[
     filtered["experiment_group"].isin(selected_groups)
  ]
else:
  filtered = filtered.iloc[0:0]

#KPI calculations
total_orders = len(filtered)
total_gmv = filtered["gmv"].sum()
average_order_value = (
  filtered["gmv"].mean() if total_orders else 0
)
on_time_rate = (
  filtered["on_time"].mean() * 100 if total_orders else 0
)

repeat_customers = (
    filtered.groupby("customer_id")["order_id"].nunique()
    .loc[lambda x: x >= 2].count()
    if total_orders else 0
)
unique_customers = (
    filtered["customer_id"].nunique() if total_orders else 0
)
repeat_rate = (
    repeat_customers / unique_customers * 100
    if unique_customers else 0
)

st.markdown("###Key performance indicators")

c1, c2, c3 = st.columns(3)
c1.metric("Delivered Orders", f"{total_orders:,}")
c2.metric("GMV", f"₹{total_gmv:,.2f}")
c3.metric("Average Order Value", f"₹{average_order_value:,.2f}")

c4, c5 = st.columns(2)
c4.metric("On-time Delivery", f"{on_time_rate:.2f}%")
c5.metric("Repeat Customer Rate", f"{repeat_rate:.2f}%")

st.divider()

if filtered.empty:
    st.warning("No orders match the selected filters.")
    st.stop()

# Contribution Margin KPIs
st.markdown("### Contribution Margin")

total_contribution = filtered["contribution_margin"].sum()

margin_per_order = (
    filtered["contribution_margin"].mean()
    if len(filtered) else 0
)

mc1, mc2 = st.columns(2)

mc1.metric(
    "Total Contribution Margin",
    f"₹{total_contribution:,.2f}"
)

mc2.metric(
    "Contribution Margin per Order",
    f"₹{margin_per_order:,.2f}"
)

st.markdown("### Order Analysis")

city_data = (
    filtered.groupby("clean_city")["order_id"]
    .nunique().reset_index(name="orders")
)
fig_city = px.bar(
    city_data,
    x="clean_city",
    y="orders",
    color="clean_city",
    title="Delivered Orders by City"
)
st.plotly_chart(fig_city, use_container_width=True)

hour_data = (
    filtered.groupby("hour")["order_id"]
    .nunique().reset_index(name="orders")
)
fig_hour = px.line(
    hour_data,
    x="hour",
    y="orders",
    markers=True,
    title="Orders by Hour"
)
st.plotly_chart(fig_hour, use_container_width=True)

week_data = (
    filtered.groupby("week")["order_id"]
    .nunique().reset_index(name="orders")
)
fig_week = px.line(
    week_data,
    x="week",
    y="orders",
    markers=True,
    title="Weekly Delivered Orders"
)
st.plotly_chart(fig_week, use_container_width=True)

st.markdown("### Day vs Night")

band_data = (
    filtered.groupby("hour_band")
    .agg(
        orders=("order_id", "nunique"),
        average_gmv=("gmv", "mean"),
        total_contribution=("contribution_margin", "sum"),
        margin_per_order=("contribution_margin", "mean")
    )
    .reset_index()
)

st.dataframe(band_data, use_container_width=True)

st.markdown("### Order-Level Details")
st.dataframe(filtered, use_container_width=True)

st.caption(
    "Day contribution margin includes goods gross margin, "
    "delivery fees, rider costs and packaging costs. "
    "Night contribution margin additionally includes allocated "
    "fixed night-store costs, including zero-order store-nights."
)

              
