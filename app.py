import pandas as pd
import plotly.express as px
import streamlit as st

# Categorical palette (fixed order, never cycled)
COLOR_CONVENTIONAL = "#2a78d6"  # slot 1 - blue
COLOR_ORGANIC = "#eb6834"       # slot 2 - orange
TYPE_COLOR_MAP = {"conventional": COLOR_CONVENTIONAL, "organic": COLOR_ORGANIC}
SEQUENTIAL_BLUE = "#2a78d6"

GRID_COLOR = "#e1e0d9"
AXIS_COLOR = "#c3c2b7"
MUTED_TEXT = "#898781"

st.set_page_config(page_title="Avocado Prices Dashboard", layout="wide")


@st.cache_data
def load_data():
    df = pd.read_csv("data/avocado.csv")
    df["Date"] = pd.to_datetime(df["Date"])
    return df


df = load_data()

st.title("Avocado Prices Dashboard")
st.caption("Exploring avocado prices, volume, and regional trends (2015-2018)")

# --- Sidebar filters ---
st.sidebar.header("Filters")

selected_types = st.sidebar.multiselect(
    "Avocado type",
    options=sorted(df["type"].unique()),
    default=sorted(df["type"].unique()),
)

min_date, max_date = df["Date"].min().date(), df["Date"].max().date()
date_range = st.sidebar.slider(
    "Date range",
    min_value=min_date,
    max_value=max_date,
    value=(min_date, max_date),
)

filtered = df[
    df["type"].isin(selected_types)
    & (df["Date"].dt.date >= date_range[0])
    & (df["Date"].dt.date <= date_range[1])
]

if filtered.empty:
    st.warning("No data matches the current filters.")
    st.stop()

chart_template = dict(
    plot_bgcolor="rgba(0,0,0,0)",
    paper_bgcolor="rgba(0,0,0,0)",
    font_color="#0b0b0b",
    xaxis=dict(gridcolor=GRID_COLOR, linecolor=AXIS_COLOR, zeroline=False),
    yaxis=dict(gridcolor=GRID_COLOR, linecolor=AXIS_COLOR, zeroline=False),
    legend_title_text="",
)

col1, col2 = st.columns(2)

# 1. Average price by avocado type
with col1:
    st.subheader("Average Price by Avocado Type")
    by_type = filtered.groupby("type", as_index=False)["AveragePrice"].mean()
    fig1 = px.bar(
        by_type,
        x="type",
        y="AveragePrice",
        color="type",
        color_discrete_map=TYPE_COLOR_MAP,
        labels={"type": "Type", "AveragePrice": "Average Price ($)"},
        text_auto=".2f",
    )
    fig1.update_traces(marker_line_width=0, textposition="outside")
    fig1.update_layout(**chart_template, showlegend=False)
    st.plotly_chart(fig1, use_container_width=True)

# 2. Average price over time
with col2:
    st.subheader("Average Price Over Time")
    over_time = (
        filtered.groupby(["Date", "type"], as_index=False)["AveragePrice"].mean()
    )
    fig2 = px.line(
        over_time,
        x="Date",
        y="AveragePrice",
        color="type",
        color_discrete_map=TYPE_COLOR_MAP,
        labels={"Date": "Date", "AveragePrice": "Average Price ($)", "type": "Type"},
    )
    fig2.update_traces(line_width=2)
    fig2.update_layout(**chart_template)
    st.plotly_chart(fig2, use_container_width=True)

col3, col4 = st.columns(2)

# 3. Top 10 regions by average price
with col3:
    st.subheader("Top 10 Regions by Average Price")
    region_prices = (
        filtered[filtered["region"] != "TotalUS"]
        .groupby("region", as_index=False)["AveragePrice"]
        .mean()
        .sort_values("AveragePrice", ascending=False)
        .head(10)
    )
    fig3 = px.bar(
        region_prices.sort_values("AveragePrice"),
        x="AveragePrice",
        y="region",
        orientation="h",
        labels={"AveragePrice": "Average Price ($)", "region": "Region"},
        text_auto=".2f",
    )
    fig3.update_traces(marker_color=SEQUENTIAL_BLUE, marker_line_width=0, textposition="outside")
    fig3.update_layout(**chart_template, showlegend=False)
    st.plotly_chart(fig3, use_container_width=True)

# 4. Price vs total volume
with col4:
    st.subheader("Price vs Total Volume")
    fig4 = px.scatter(
        filtered,
        x="Total_Volume",
        y="AveragePrice",
        color="type",
        color_discrete_map=TYPE_COLOR_MAP,
        opacity=0.5,
        labels={
            "Total_Volume": "Total Volume (log scale)",
            "AveragePrice": "Average Price ($)",
            "type": "Type",
        },
        log_x=True,
    )
    fig4.update_traces(marker=dict(size=6, line_width=0))
    fig4.update_layout(**chart_template)
    st.plotly_chart(fig4, use_container_width=True)

with st.expander("View filtered data"):
    st.dataframe(filtered)
