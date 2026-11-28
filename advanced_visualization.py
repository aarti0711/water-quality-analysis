
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go
import os

# ==========================================
# 1. LOAD DATASET
# ==========================================

df = pd.read_csv("dataset/final_water_quality.csv")

df["DATE"] = pd.to_datetime(df["DATE"])

# Create output folder
os.makedirs("output/interactive", exist_ok=True)

print("\n======================================")
print("WATER QUALITY ADVANCED VISUALIZATION")
print("======================================")

print("\nDataset Loaded Successfully!")

print("\nDataset Shape:")
print(df.shape)

print("\nFirst 5 Records:")
print(df.head())


# ==========================================
# 2. LOCATION-WISE SUMMARY
# ==========================================

location_summary = df.groupby("LOCATION").agg({
    "PH": "mean",
    "TEMPERATURE": "mean",
    "TURBIDITY": "mean",
    "DISSOLVED_OXYGEN": "mean",
    "CONDUCTIVITY": "mean",
    "TDS": "mean",
    "HARDNESS": "mean"
}).reset_index()

location_summary = location_summary.round(2)

print("\nLocation-wise Summary:")
print(location_summary)


# ==========================================
# 3. MONTHLY SUMMARY
# ==========================================

df["MONTH"] = df["DATE"].dt.to_period("M").astype(str)

monthly_summary = df.groupby("MONTH").agg({
    "PH": "mean",
    "TEMPERATURE": "mean",
    "TURBIDITY": "mean",
    "DISSOLVED_OXYGEN": "mean",
    "TDS": "mean"
}).reset_index()

monthly_summary = monthly_summary.round(2)

print("\nMonthly Summary:")
print(monthly_summary)


# ==========================================
# 4. CHART 1 - AVERAGE pH BY LOCATION
# ==========================================

fig1 = px.bar(
    location_summary,
    x="LOCATION",
    y="PH",
    color="LOCATION",
    text_auto=".2f",
    title="Average pH by Location",
    labels={
        "LOCATION": "City",
        "PH": "Average pH"
    }
)

fig1.update_layout(
    template="plotly_white",
    title_x=0.5
)

fig1.write_html(
    "output/interactive/average_ph.html"
)

fig1.show()


# ==========================================
# 5. CHART 2 - MONTHLY TEMPERATURE TREND
# ==========================================

fig2 = px.line(
    monthly_summary,
    x="MONTH",
    y="TEMPERATURE",
    markers=True,
    text="TEMPERATURE",
    title="Monthly Average Water Temperature",
    labels={
        "MONTH": "Month",
        "TEMPERATURE": "Temperature (°C)"
    }
)

fig2.update_traces(
    texttemplate="%{text:.2f}",
    textposition="top center"
)

fig2.update_layout(
    template="plotly_white",
    title_x=0.5
)

fig2.write_html(
    "output/interactive/monthly_temperature.html"
)

fig2.show()


# ==========================================
# 6. CHART 3 - AVERAGE TURBIDITY
# ==========================================

fig3 = px.bar(
    location_summary,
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

fig3.update_layout(
    template="plotly_white",
    title_x=0.5
)

fig3.write_html(
    "output/interactive/average_turbidity.html"
)

fig3.show()


# ==========================================
# 7. CHART 4 - DISSOLVED OXYGEN COMPARISON
# ==========================================

fig4 = px.bar(
    location_summary,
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

fig4.update_layout(
    template="plotly_white",
    title_x=0.5
)

fig4.write_html(
    "output/interactive/average_dissolved_oxygen.html"
)

fig4.show()


# ==========================================
# 8. CHART 5 - pH VS TURBIDITY
# ==========================================

fig5 = px.scatter(
    df,
    x="PH",
    y="TURBIDITY",
    color="LOCATION",
    size="TDS",
    hover_data=[
        "DATE",
        "TEMPERATURE",
        "DISSOLVED_OXYGEN"
    ],
    title="pH vs Turbidity Analysis",
    labels={
        "PH": "pH Level",
        "TURBIDITY": "Turbidity (NTU)",
        "TDS": "Total Dissolved Solids"
    }
)

fig5.update_layout(
    template="plotly_white",
    title_x=0.5
)

fig5.write_html(
    "output/interactive/ph_vs_turbidity.html"
)

fig5.show()


# ==========================================
# 9. CHART 6 - TDS BY LOCATION
# ==========================================

fig6 = px.bar(
    location_summary,
    x="LOCATION",
    y="TDS",
    color="LOCATION",
    text_auto=".2f",
    title="Average Total Dissolved Solids by Location",
    labels={
        "LOCATION": "City",
        "TDS": "TDS (mg/L)"
    }
)

fig6.update_layout(
    template="plotly_white",
    title_x=0.5
)

fig6.write_html(
    "output/interactive/average_tds.html"
)

fig6.show()


# ==========================================
# 10. CHART 7 - RECORDS PER LOCATION
# ==========================================

location_count = (
    df["LOCATION"]
    .value_counts()
    .rename_axis("LOCATION")
    .reset_index(name="RECORD_COUNT")
)

fig7 = px.pie(
    location_count,
    names="LOCATION",
    values="RECORD_COUNT",
    hole=0.35,
    title="Water Quality Records by Location"
)

fig7.update_traces(
    textinfo="label+percent+value"
)

fig7.update_layout(
    template="plotly_white",
    title_x=0.5
)

fig7.write_html(
    "output/interactive/location_distribution.html"
)

fig7.show()


# ==========================================
# 11. CHART 8 - TURBIDITY BOX PLOT
# ==========================================

fig8 = px.box(
    df,
    x="LOCATION",
    y="TURBIDITY",
    color="LOCATION",
    points="all",
    title="Turbidity Distribution by Location",
    labels={
        "LOCATION": "City",
        "TURBIDITY": "Turbidity (NTU)"
    }
)

fig8.update_layout(
    template="plotly_white",
    title_x=0.5
)

fig8.write_html(
    "output/interactive/turbidity_boxplot.html"
)

fig8.show()


# ==========================================
# 12. CHART 9 - MONTHLY pH TREND
# ==========================================

fig9 = px.line(
    monthly_summary,
    x="MONTH",
    y="PH",
    markers=True,
    text="PH",
    title="Monthly Average pH Trend",
    labels={
        "MONTH": "Month",
        "PH": "Average pH"
    }
)

fig9.update_traces(
    texttemplate="%{text:.2f}",
    textposition="top center"
)

fig9.update_layout(
    template="plotly_white",
    title_x=0.5
)

fig9.write_html(
    "output/interactive/monthly_ph.html"
)

fig9.show()


# ==========================================
# 13. CHART 10 - CORRELATION HEATMAP
# ==========================================

numeric_columns = [
    "PH",
    "TEMPERATURE",
    "TURBIDITY",
    "DISSOLVED_OXYGEN",
    "CONDUCTIVITY",
    "TDS",
    "HARDNESS"
]

correlation = df[numeric_columns].corr()

fig10 = px.imshow(
    correlation,
    text_auto=".2f",
    color_continuous_scale="RdBu_r",
    aspect="auto",
    title="Water Quality Parameter Correlation"
)

fig10.update_layout(
    template="plotly_white",
    title_x=0.5
)

fig10.write_html(
    "output/interactive/correlation_heatmap.html"
)

fig10.show()


# ==========================================
# 14. EXPORT SUMMARY FILES
# ==========================================

location_summary.to_csv(
    "output/interactive/location_summary.csv",
    index=False
)

monthly_summary.to_csv(
    "output/interactive/monthly_summary.csv",
    index=False
)

print("\nSummary CSV files exported successfully!")


# ==========================================
# 15. FINAL ANALYSIS SUMMARY
# ==========================================

print("\n======================================")
print("FINAL WATER QUALITY SUMMARY")
print("======================================")

print("Total Records:", len(df))

print("Total Locations:", df["LOCATION"].nunique())

print("Average pH:", round(df["PH"].mean(), 2))

print(
    "Average Temperature:",
    round(df["TEMPERATURE"].mean(), 2)
)

print(
    "Average Turbidity:",
    round(df["TURBIDITY"].mean(), 2)
)

print(
    "Average Dissolved Oxygen:",
    round(df["DISSOLVED_OXYGEN"].mean(), 2)
)

print(
    "Highest Average pH Location:",
    location_summary.loc[
        location_summary["PH"].idxmax(),
        "LOCATION"
    ]
)

print(
    "Highest Average Turbidity Location:",
    location_summary.loc[
        location_summary["TURBIDITY"].idxmax(),
        "LOCATION"
    ]
)

print("\nAll Interactive Charts Generated Successfully!")

print("\nCheck output/interactive folder.")

print("\n======================================")