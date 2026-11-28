
import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import os

# ==========================================
# 1. PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="Water Quality Dashboard",
    page_icon="💧",
    layout="wide"
)

# ==========================================
# 2. CUSTOM CSS
# ==========================================

st.markdown("""
<style>

.main {
    background-color: #f5f8fc;
}

h1 {
    color: #1261a0;
}

.metric-card {
    background-color: #eaf4ff;
    padding: 15px;
    border-radius: 10px;
    text-align: center;
}

</style>
""", unsafe_allow_html=True)


# ==========================================
# 3. LOAD DATASET
# ==========================================

@st.cache_data
def load_data():

    df = pd.read_csv("dataset/final_water_quality.csv")

    df["DATE"] = pd.to_datetime(df["DATE"])

    return df


try:
    df = load_data()

except FileNotFoundError:
    st.error(
        "Dataset not found. Please check "
        "dataset/final_water_quality.csv"
    )
    st.stop()


# ==========================================
# 4. DASHBOARD TITLE
# ==========================================

st.title("💧 Water Quality Analysis Dashboard")

st.write(
    "Interactive analysis of water quality "
    "measurements across different locations."
)

st.divider()


# ==========================================
# 5. SIDEBAR FILTERS
# ==========================================

st.sidebar.header("Dashboard Filters")

# Location filter

locations = sorted(df["LOCATION"].dropna().unique())

selected_locations = st.sidebar.multiselect(
    "Select Location",
    options=locations,
    default=locations
)

# Date filter

min_date = df["DATE"].min().date()
max_date = df["DATE"].max().date()

start_date = st.sidebar.date_input(
    "Start Date",
    value=min_date,
    min_value=min_date,
    max_value=max_date
)

end_date = st.sidebar.date_input(
    "End Date",
    value=max_date,
    min_value=min_date,
    max_value=max_date
)


# ==========================================
# 6. FILTER DATASET
# ==========================================

if start_date > end_date:

    st.error("Start date cannot be after end date.")
    st.stop()

filtered_df = df[
    (df["LOCATION"].isin(selected_locations)) &
    (df["DATE"].dt.date >= start_date) &
    (df["DATE"].dt.date <= end_date)
].copy()


if filtered_df.empty:

    st.warning("No records found for selected filters.")
    st.stop()


# ==========================================
# 7. SUMMARY CARDS
# ==========================================

st.subheader("Water Quality Overview")

col1, col2, col3, col4 = st.columns(4)

with col1:

    st.metric(
        label="Total Records",
        value=len(filtered_df)
    )

with col2:

    st.metric(
        label="Average pH",
        value=round(filtered_df["PH"].mean(), 2)
    )

with col3:

    st.metric(
        label="Average Temperature",
        value=f"{filtered_df['TEMPERATURE'].mean():.2f} °C"
    )

with col4:

    st.metric(
        label="Average Turbidity",
        value=f"{filtered_df['TURBIDITY'].mean():.2f} NTU"
    )

st.divider()


# ==========================================
# 8. SECOND ROW SUMMARY CARDS
# ==========================================

col5, col6, col7 = st.columns(3)

with col5:

    st.metric(
        label="Average Dissolved Oxygen",
        value=f"{filtered_df['DISSOLVED_OXYGEN'].mean():.2f} mg/L"
    )

with col6:

    st.metric(
        label="Average TDS",
        value=f"{filtered_df['TDS'].mean():.2f} mg/L"
    )

with col7:

    st.metric(
        label="Average Hardness",
        value=f"{filtered_df['HARDNESS'].mean():.2f} mg/L"
    )

st.divider()


# ==========================================
# 9. LOCATION-WISE pH ANALYSIS
# ==========================================

st.subheader("Average pH by Location")

ph_summary = (
    filtered_df.groupby("LOCATION", as_index=False)["PH"]
    .mean()
)

fig1 = px.bar(
    ph_summary,
    x="LOCATION",
    y="PH",
    color="LOCATION",
    text_auto=".2f",
    title="Average pH Comparison",
    labels={
        "LOCATION": "City",
        "PH": "Average pH"
    }
)

fig1.update_layout(
    template="plotly_white"
)

st.plotly_chart(fig1, use_container_width=True)


# ==========================================
# 10. TURBIDITY ANALYSIS
# ==========================================

st.subheader("Turbidity Analysis")

turbidity_summary = (
    filtered_df.groupby("LOCATION", as_index=False)["TURBIDITY"]
    .mean()
)

fig2 = px.bar(
    turbidity_summary,
    x="LOCATION",
    y="TURBIDITY",
    color="LOCATION",
    text_auto=".2f",
    title="Average Turbidity by Location",
    labels={
        "LOCATION": "City",
        "TURBIDITY": "Turbidity (NTU)"
    }
)

fig2.update_layout(
    template="plotly_white"
)

st.plotly_chart(fig2, use_container_width=True)


# ==========================================
# 11. DISSOLVED OXYGEN ANALYSIS
# ==========================================

st.subheader("Dissolved Oxygen Analysis")

oxygen_summary = (
    filtered_df.groupby("LOCATION", as_index=False)
    ["DISSOLVED_OXYGEN"].mean()
)

fig3 = px.bar(
    oxygen_summary,
    x="LOCATION",
    y="DISSOLVED_OXYGEN",
    color="LOCATION",
    text_auto=".2f",
    title="Average Dissolved Oxygen by Location",
    labels={
        "LOCATION": "City",
        "DISSOLVED_OXYGEN": "Dissolved Oxygen (mg/L)"
    }
)

fig3.update_layout(
    template="plotly_white"
)

st.plotly_chart(fig3, use_container_width=True)


# ==========================================
# 12. MONTHLY TEMPERATURE TREND
# ==========================================

st.subheader("Monthly Temperature Trend")

monthly_df = filtered_df.copy()

monthly_df["MONTH"] = (
    monthly_df["DATE"]
    .dt.to_period("M")
    .astype(str)
)

monthly_temperature = (
    monthly_df.groupby("MONTH", as_index=False)
    ["TEMPERATURE"].mean()
)

fig4 = px.line(
    monthly_temperature,
    x="MONTH",
    y="TEMPERATURE",
    markers=True,
    title="Monthly Average Temperature",
    labels={
        "MONTH": "Month",
        "TEMPERATURE": "Temperature (°C)"
    }
)

fig4.update_layout(
    template="plotly_white"
)

st.plotly_chart(fig4, use_container_width=True)


# ==========================================
# 13. MONTHLY pH TREND
# ==========================================

st.subheader("Monthly pH Trend")

monthly_ph = (
    monthly_df.groupby("MONTH", as_index=False)["PH"]
    .mean()
)

fig5 = px.line(
    monthly_ph,
    x="MONTH",
    y="PH",
    markers=True,
    title="Monthly Average pH",
    labels={
        "MONTH": "Month",
        "PH": "Average pH"
    }
)

fig5.update_layout(
    template="plotly_white"
)

st.plotly_chart(fig5, use_container_width=True)


# ==========================================
# 14. CORRELATION HEATMAP
# ==========================================

st.subheader("Water Quality Correlation")

numeric_columns = [
    "PH",
    "TEMPERATURE",
    "TURBIDITY",
    "DISSOLVED_OXYGEN",
    "CONDUCTIVITY",
    "TDS",
    "HARDNESS"
]

correlation = filtered_df[numeric_columns].corr()

fig6 = px.imshow(
    correlation,
    text_auto=".2f",
    color_continuous_scale="RdBu_r",
    aspect="auto",
    title="Correlation Between Water Quality Parameters"
)

fig6.update_layout(
    template="plotly_white"
)

st.plotly_chart(fig6, use_container_width=True)


# ==========================================
# 15. DATA TABLE
# ==========================================

st.subheader("Filtered Water Quality Records")

st.dataframe(
    filtered_df,
    use_container_width=True
)


# ==========================================
# 16. DOWNLOAD FILTERED DATASET
# ==========================================

st.subheader("Download Filtered Dataset")

csv_data = filtered_df.to_csv(index=False).encode("utf-8")

st.download_button(
    label="Download CSV",
    data=csv_data,
    file_name="filtered_water_quality.csv",
    mime="text/csv"
)


# ==========================================
# 17. LOCATION-WISE SUMMARY TABLE
# ==========================================

st.subheader("Location-wise Statistical Summary")

summary = filtered_df.groupby("LOCATION").agg({
    "PH": "mean",
    "TEMPERATURE": "mean",
    "TURBIDITY": "mean",
    "DISSOLVED_OXYGEN": "mean",
    "CONDUCTIVITY": "mean",
    "TDS": "mean",
    "HARDNESS": "mean"
}).round(2)

st.dataframe(
    summary,
    use_container_width=True
)


# ==========================================
# 18. FOOTER
# ==========================================

st.divider()

st.caption(
    "Water Quality Analysis Dashboard | "
    "Built using Python, Pandas, Plotly and Streamlit"
)

st.caption(
    "Practice dataset only. Results are not a "
    "certified assessment of drinking-water safety."
)
