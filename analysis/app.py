
import streamlit as st
import pandas as pd

# --------------------------------------------------
# PAGE CONFIGURATION
# --------------------------------------------------

st.set_page_config(
    page_title="Zippto Night Owl Analytics",
    page_icon="🌙",
    layout="wide"
)

st.title("🌙 Zippto Night Owl – Business Analytics")
st.caption("Night Delivery Performance | 28 September – 23 November 2026")


# --------------------------------------------------
# LOAD DATA
# --------------------------------------------------

orders = pd.read_csv("cleaned_data/orders_deduplicated.csv")
assignments = pd.read_csv("experiment_assignment.csv")
rider_costs = pd.read_csv("cost_rider_by_hour.csv")
stores = pd.read_csv("cleaned_data/stores_standardized.csv")


# --------------------------------------------------
# PREPARE DELIVERED ORDERS
# --------------------------------------------------

delivered = orders[
    (orders["status"] == "DELIVERED") &
    (orders["is_test"] == False)
].copy()

delivered["created_at_ist"] = pd.to_datetime(
    delivered["created_at_ist"]
)

delivered = delivered[
    delivered["created_at_ist"] >= "2026-09-28"
].copy()

delivered["hour"] = delivered["created_at_ist"].dt.hour

delivered["period"] = delivered["hour"].apply(
    lambda h: "Night" if 0 <= h < 4 else "Day"
)

delivered["week"] = (
    delivered["created_at_ist"].dt.to_period("W").astype(str)
)


# --------------------------------------------------
# ATTACH EXPERIMENT GROUP
# --------------------------------------------------

delivered = delivered.merge(
    assignments[["customer_id", "experiment_group"]],
    on="customer_id",
    how="left"
)


# --------------------------------------------------
# ATTACH RIDER COST
# --------------------------------------------------

delivered = delivered.merge(
    rider_costs,
    on="hour",
    how="left"
)

delivered["discount"] = delivered["discount"].fillna(0)
delivered["delivery_fee"] = delivered["delivery_fee"].fillna(0)


# --------------------------------------------------
# CALCULATE VARIABLE CONTRIBUTION MARGIN
# --------------------------------------------------

delivered["variable_margin"] = (
    0.22 * (delivered["gmv"] - delivered["discount"])
    + delivered["delivery_fee"]
    - delivered["rider_cost_per_order"]
    - 7
)


# --------------------------------------------------
# CALCULATE FIXED NIGHT STORE COST
# --------------------------------------------------

launch_start = pd.Timestamp("2026-09-28")
last_date = pd.Timestamp("2026-11-23")

total_nights = (last_date - launch_start).days + 1

stores["night_enabled"] = (
    stores["night_enabled"]
    .astype(str)
    .str.lower()
    .isin(["true", "1"])
)

night_enabled_stores = stores[
    stores["night_enabled"] == True
]

number_of_night_stores = len(night_enabled_stores)

night_store_cost = (
    number_of_night_stores * total_nights * 2300
)

total_night_orders = len(
    delivered[delivered["period"] == "Night"]
)

store_cost_per_night_order = (
    night_store_cost / total_night_orders
    if total_night_orders > 0 else 0
)


# --------------------------------------------------
# SIDEBAR FILTERS
# --------------------------------------------------

st.sidebar.header("Dashboard Filters")

cities = ["All"] + sorted(
    delivered["city"].dropna().unique().tolist()
)

city = st.sidebar.selectbox("City", cities)

period = st.sidebar.selectbox(
    "Hour Band",
    ["All", "Day", "Night"]
)

experiment = st.sidebar.selectbox(
    "Experiment Group",
    ["All", "control", "free_delivery"]
)

weeks = ["All"] + sorted(
    delivered["week"].dropna().unique().tolist()
)

week = st.sidebar.selectbox("Week", weeks)


# --------------------------------------------------
# APPLY FILTERS
# --------------------------------------------------

filtered = delivered.copy()

if city != "All":
    filtered = filtered[filtered["city"] == city]

if period != "All":
    filtered = filtered[filtered["period"] == period]

if experiment != "All":
    filtered = filtered[
        filtered["experiment_group"] == experiment
    ]

if week != "All":
    filtered = filtered[filtered["week"] == week]


# --------------------------------------------------
# KPI CALCULATIONS
# --------------------------------------------------

total_orders = len(filtered)
total_gmv = filtered["gmv"].sum()

aov = (
    total_gmv / total_orders
    if total_orders > 0 else 0
)

on_time = (
    (
        filtered["delivered_minutes"]
        <= filtered["promised_minutes"]
    ).mean() * 100
    if total_orders > 0 else 0
)

margin_per_order = (
    filtered["variable_margin"].mean()
    if total_orders > 0 else 0
)


# --------------------------------------------------
# DISPLAY KPIs
# --------------------------------------------------

st.subheader("Business Performance")

c1, c2, c3, c4, c5 = st.columns(5)

c1.metric("Delivered Orders", f"{total_orders:,}")
c2.metric("GMV", f"₹{total_gmv:,.0f}")
c3.metric("Average Order Value", f"₹{aov:,.2f}")
c4.metric("On-Time Delivery", f"{on_time:.2f}%")
c5.metric(
    "Variable Margin / Order",
    f"₹{margin_per_order:,.2f}"
)

st.caption(
    "Variable margin excludes allocated fixed night-store costs."
)

st.divider()


# --------------------------------------------------
# ORDER PERFORMANCE BY CITY
# --------------------------------------------------

st.subheader("Order Performance by City")

if not filtered.empty:

    city_data = (
        filtered.groupby("city")
        .agg(
            Orders=("order_id", "count"),
            GMV=("gmv", "sum")
        )
        .reset_index()
    )

    st.bar_chart(
        city_data,
        x="city",
        y="Orders"
    )

else:
    st.info("No order data for the selected filters.")


# --------------------------------------------------
# DAY VS NIGHT PERFORMANCE
# --------------------------------------------------

st.subheader("Day vs Night Performance")

if not filtered.empty:

    period_data = (
        filtered.groupby("period")
        .agg(
            Orders=("order_id", "count"),
            GMV=("gmv", "sum"),
            Average_Margin=("variable_margin", "mean")
        )
        .reset_index()
    )

    st.dataframe(
        period_data.round(2),
        use_container_width=True
    )

    st.bar_chart(
        period_data,
        x="period",
        y="Orders"
    )

else:
    st.info("No Day/Night data available.")


# --------------------------------------------------
# WEEKLY ORDER TRENDS
# --------------------------------------------------

st.subheader("Weekly Order Trends")

weekly = (
    filtered.groupby(["week", "period"])
    .size()
    .reset_index(name="Orders")
)

if not weekly.empty:

    weekly_chart = weekly.pivot(
        index="week",
        columns="period",
        values="Orders"
    ).fillna(0)

    st.line_chart(weekly_chart)

else:
    st.info("No weekly order data for the selected filters.")


# --------------------------------------------------
# CUSTOMER REPEAT RATE
# --------------------------------------------------

st.subheader("Customer Repeat Rate")

repeat_base = delivered[
    delivered["period"] == "Night"
].copy()

if city != "All":
    repeat_base = repeat_base[
        repeat_base["city"] == city
    ]

if experiment != "All":
    repeat_base = repeat_base[
        repeat_base["experiment_group"] == experiment
    ]

night_customers = repeat_base.groupby(
    "customer_id"
).size()

repeat_rate = (
    (night_customers >= 2).mean() * 100
    if len(night_customers) > 0 else 0
)

st.metric(
    "Night Repeat Rate Since Launch",
    f"{repeat_rate:.2f}%"
)

st.caption(
    "City and experiment filters apply. Week and hour-band filters "
    "do not affect this since-launch metric."
)


# --------------------------------------------------
# REFUND ANALYSIS
# --------------------------------------------------

st.subheader("Refund Analysis")

refunds = orders[
    (orders["status"] == "REFUNDED") &
    (orders["is_test"] == False)
].copy()

refunds["original_order_id"] = refunds["order_id"].str.replace(
    "-R", "", regex=False
)

originals = delivered.merge(
    refunds,
    left_on="order_id",
    right_on="original_order_id",
    suffixes=("_original", "_refund")
)

if city != "All":
    originals = originals[
        originals["city_original"] == city
    ]

if period != "All":
    originals = originals[
        originals["period"] == period
    ]

if experiment != "All":
    originals = originals[
        originals["experiment_group"] == experiment
    ]

if week != "All":
    originals = originals[
        originals["week"] == week
    ]

refund_summary = originals.groupby("period").agg(
    Refunded_GMV=(
        "gmv_refund",
        lambda x: abs(x.sum())
    )
)

gmv_summary = filtered.groupby("period")["gmv"].sum()

refund_summary = refund_summary.reindex(
    gmv_summary.index,
    fill_value=0
)

refund_summary["GMV"] = gmv_summary

refund_summary["Refund_Rate_Percent"] = (
    refund_summary["Refunded_GMV"]
    / refund_summary["GMV"] * 100
)

st.dataframe(
    refund_summary.round(2),
    use_container_width=True
)

st.caption(
    f"Matched refund records: {len(originals):,}"
)


# --------------------------------------------------
# CONTRIBUTION MARGIN ANALYSIS
# --------------------------------------------------

st.subheader("Contribution Margin Analysis")

# This overall calculation is independent of dashboard filters.
# It includes all night-enabled stores and all 57 calendar nights.

margin_summary = (
    delivered.groupby("period")
    .agg(
        Orders=("order_id", "count"),
        Variable_Margin=("variable_margin", "sum")
    )
)

margin_summary["Store_Cost"] = 0.0

if "Night" in margin_summary.index:
    margin_summary.loc["Night", "Store_Cost"] = night_store_cost

margin_summary["Total_Contribution"] = (
    margin_summary["Variable_Margin"]
    - margin_summary["Store_Cost"]
)

margin_summary["Contribution_Per_Order"] = (
    margin_summary["Total_Contribution"]
    / margin_summary["Orders"]
)

margin_summary = margin_summary.rename(
    columns={
        "Variable_Margin": "Variable Contribution",
        "Store_Cost": "Fixed Night Store Cost",
        "Total_Contribution": "Total Contribution",
        "Contribution_Per_Order": "Contribution Per Order"
    }
)

st.dataframe(
    margin_summary.round(2),
    use_container_width=True
)

m1, m2 = st.columns(2)

day_margin = (
    margin_summary.loc["Day", "Contribution Per Order"]
    if "Day" in margin_summary.index else 0
)

night_margin = (
    margin_summary.loc["Night", "Contribution Per Order"]
    if "Night" in margin_summary.index else 0
)

m1.metric(
    "Day Contribution Margin / Order",
    f"₹{day_margin:,.2f}"
)

m2.metric(
    "Night Contribution Margin / Order",
    f"₹{night_margin:,.2f}"
)

st.caption(
    f"Fixed night-store cost: ₹{night_store_cost:,.0f} | "
    f"{number_of_night_stores} night-enabled stores | "
    f"{total_nights} calendar nights. "
    "This overall contribution margin is not affected by sidebar filters."
)


# --------------------------------------------------
# DETAILED ORDER DATA
# --------------------------------------------------

st.subheader("Detailed Order Data")

if not filtered.empty:

    st.dataframe(
        filtered[
            [
                "order_id",
                "customer_id",
                "city",
                "created_at_ist",
                "period",
                "experiment_group",
                "gmv",
                "discount",
                "delivery_fee",
                "variable_margin",
                "promised_minutes",
                "delivered_minutes"
            ]
        ],
        use_container_width=True
    )

else:
    st.info("No detailed order data for the selected filters.")


# --------------------------------------------------
# FOOTER
# --------------------------------------------------

st.caption(
    "Data source: cleaned Zippto orders, experiment assignments, "
    "store information and rider cost data."
)
