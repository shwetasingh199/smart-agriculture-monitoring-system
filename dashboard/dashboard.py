import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import sys
import os

from streamlit_autorefresh import st_autorefresh

# ----------------------------
# PROJECT ROOT FIX
# ----------------------------

project_root = os.path.abspath(
    os.path.join(os.path.dirname(__file__), "..")
)

sys.path.append(project_root)

# ----------------------------
# IMPORT SERVICES
# ----------------------------

from app.data_service import DataService
from app.analytics import Analytics

# ----------------------------
# PAGE CONFIG
# ----------------------------

st.set_page_config(
    page_title="Smart Agriculture Monitoring System",
    page_icon="🌾",
    layout="wide"
)

# ----------------------------
# AUTO REFRESH
# ----------------------------

st_autorefresh(
    interval=5000,
    key="datarefresh"
)

# ----------------------------
# LOAD DATA
# ----------------------------

service = DataService()
analytics = Analytics()

df = service.load_csv()
df["Timestamp"] = pd.to_datetime(
    df["Timestamp"]
)

df = df.sort_values(
    by="Timestamp"
)
if len(df) == 0:
    st.error("No sensor data available.")
    st.stop()

st.sidebar.subheader("Farm Configuration")

farm_name = st.sidebar.text_input(
    "Farm Name",
    value="My Smart Farm",
    key="farm_name"
)

farm_location = st.sidebar.text_input(
    "Location",
    value="Punjab",
    key="farm_location"
)

crop_type = st.sidebar.selectbox(
    "Crop",
    [
        "Wheat",
        "Rice",
        "Cotton",
        "Sugarcane",
        "Maize",
        "Vegetables"
    ],
    key="crop_type"
)

farm_area = st.sidebar.number_input(
    "Farm Area (Acres)",
    min_value=1,
    value=5,
    key="farm_area"
)

crop_thresholds = {
    "Wheat": 35,
    "Rice": 60,
    "Cotton": 30,
    "Sugarcane": 50,
    "Maize": 40,
    "Vegetables": 45
}

moisture_threshold = crop_thresholds[crop_type]

st.sidebar.title("🌾 Farm Controls")
manual_pump = st.sidebar.toggle(
    "Force Pump ON",
    key="manual_pump"
)
scenario = st.sidebar.selectbox(
    "Simulation Scenario",
    [
        "Normal",
        "Drought",
        "Rainy",
        "Heat Wave"
    ]
)

latest = df.iloc[-1]

auto_pump = "OFF"

if latest["Soil Moisture"] < moisture_threshold:
    auto_pump = "ON"

current_pump_status = (
    "ON" if manual_pump else auto_pump
)
# -----------------------
# SIDEBAR
# ----------------------------

st.sidebar.markdown("---")


st.sidebar.success("Simulation Running")
profile = pd.DataFrame({
    "Farm Name": [farm_name],
    "Location": [farm_location],
    "Crop": [crop_type],
    "Area": [farm_area]
})

os.makedirs(
    "data",
    exist_ok=True
)

profile.to_csv(
    os.path.join(
        project_root,
        "data",
        "farm_profile.csv"
    ),
    index=False
)
st.sidebar.markdown("---")

st.sidebar.subheader("Manual Control")

if manual_pump:
    st.sidebar.success(
        "Pump Activated Manually"
    )

# ----------------------------
# TITLE
# ----------------------------

st.title("🌾 Smart Agriculture Monitoring System")

st.caption(
    "Industry-Level Smart Farming Dashboard"
)

# ----------------------------
# FARM SUMMARY CARD
# ----------------------------

st.subheader("🏡 Farm Profile")

f1, f2, f3, f4 = st.columns(4)

f1.metric(
    "Farm Name",
    farm_name
)

f2.metric(
    "Location",
    farm_location
)

f3.metric(
    "Crop",
    crop_type
)

f4.metric(
    "Area",
    f"{farm_area} Acres"
)
# ----------------------------
# KPI SECTION
# ----------------------------

st.subheader("Live Farm Status")

c1,c2,c3,c4,c5 = st.columns(5)

c1.metric(
    "Soil Moisture",
    latest["Soil Moisture"]
)

c2.metric(
    "Temperature",
    latest["Temperature"]
)

c3.metric(
    "Humidity",
    latest["Humidity"]
)

c4.metric(
    "Water Level",
    latest["Water Level"]
)

c5.metric(
    "Pump",
    current_pump_status
)

st.subheader("Irrigation Decision")

if current_pump_status == "ON":

    st.warning(
        f"""
        Pump Activated

        Soil Moisture: {latest['Soil Moisture']}

        Threshold for {crop_type}: {moisture_threshold}
        """
    )

else:

    st.success(
        f"""
        No Irrigation Needed

        Soil Moisture: {latest['Soil Moisture']}

        Threshold: {moisture_threshold}
        """
    )
# ----------------------------
# FARM HEALTH SCORE
# ----------------------------

st.subheader("Farm Health Score")

score = 100

if latest["Soil Moisture"] < 30:
    score -= 30

if latest["Temperature"] > 40:
    score -= 20

if latest["Humidity"] < 30:
    score -= 20

score = max(score,0)

st.progress(score)

st.write(
    f"Overall Farm Health: {score}/100"
)

# ----------------------------
# ALERT CENTER
# ----------------------------

st.subheader("Alert Center")

alerts = []

if latest["Soil Moisture"] < 30:
    alerts.append(
        "⚠ LOW SOIL MOISTURE DETECTED"
    )

if latest["Temperature"] > 35:
    alerts.append(
        "🔥 HIGH TEMPERATURE DETECTED"
    )

if latest["Water Level"] < 20:
    alerts.append(
        "🚨 LOW WATER LEVEL DETECTED"
    )

if len(alerts) > 0:

    for alert in alerts:
        st.error(alert)

else:
    st.success(
        "All systems operating normally"
    )

# ----------------------------
# FARM OVERVIEW
# ----------------------------

st.subheader("Farm Overview")

col1,col2 = st.columns(2)

with col1:

    soil_fig = px.pie(
        names=[
            "Healthy Soil",
            "Dry Soil"
        ],
        values=[
            latest["Soil Moisture"],
            max(
                0,
                100-latest["Soil Moisture"]
            )
        ],
        title="Soil Condition"
    )

    st.plotly_chart(
        soil_fig,
        use_container_width=True
    )

with col2:

    env_fig = px.bar(
        x=[
            "Temperature",
            "Humidity",
            "Water Level"
        ],
        y=[
            latest["Temperature"],
            latest["Humidity"],
            latest["Water Level"]
        ],
        title="Environmental Conditions"
    )

    st.plotly_chart(
        env_fig,
        use_container_width=True
    )

# ----------------------------
# HISTORICAL ANALYTICS
# ----------------------------

st.subheader("Historical Analytics")

avg_soil = round(
    df["Soil Moisture"].mean(),
    2
)

avg_temp = round(
    df["Temperature"].mean(),
    2
)

avg_humidity = round(
    df["Humidity"].mean(),
    2
)

avg_water = round(
    df["Water Level"].mean(),
    2
)

a1,a2,a3,a4 = st.columns(4)

a1.metric(
    "Avg Moisture",
    avg_soil
)

a2.metric(
    "Avg Temp",
    avg_temp
)

a3.metric(
    "Avg Humidity",
    avg_humidity
)

a4.metric(
    "Avg Water",
    avg_water
)

# ----------------------------
# PREPARE TREND DATA
# ----------------------------

recent_df = (
    df.sort_values("Timestamp")
      .drop_duplicates()
      .tail(50)
      .copy()
)

recent_df["Timestamp"] = pd.to_datetime(
    recent_df["Timestamp"]
)

recent_df = recent_df.sort_values(
    by="Timestamp"
)

# ----------------------------
# SOIL MOISTURE TREND
# ----------------------------

st.subheader("🌱 Soil Moisture Trend")

soil_chart = px.line(
    recent_df,
    x="Timestamp",
    y="Soil Moisture",
    title="Soil Moisture Over Time"
)

soil_chart.update_layout(
    hovermode="x unified"
)

soil_chart.update_xaxes(
    tickformat="%H:%M:%S"
)

st.plotly_chart(
    soil_chart,
    use_container_width=True
)

# ----------------------------
# TEMPERATURE TREND
# ----------------------------

st.subheader("🌡 Temperature Trend")

temp_chart = px.line(
    recent_df,
    x="Timestamp",
    y="Temperature",
    title="Temperature Over Time"
)

temp_chart.update_layout(
    hovermode="x unified"
)

temp_chart.update_xaxes(
    tickformat="%H:%M:%S"
)

st.plotly_chart(
    temp_chart,
    use_container_width=True
)

# ----------------------------
# HUMIDITY TREND
# ----------------------------

st.subheader("💧 Humidity Trend")

humidity_chart = px.line(
    recent_df,
    x="Timestamp",
    y="Humidity",
    title="Humidity Over Time"
)

humidity_chart.update_layout(
    hovermode="x unified"
)

humidity_chart.update_xaxes(
    tickformat="%H:%M:%S"
)

st.plotly_chart(
    humidity_chart,
    use_container_width=True
)

# ----------------------------
# WATER LEVEL TREND
# ----------------------------

st.subheader("🚰 Water Level Trend")

water_chart = px.line(
    recent_df,
    x="Timestamp",
    y="Water Level",
    title="Water Level Over Time"
)

water_chart.update_layout(
    hovermode="x unified"
)

water_chart.update_xaxes(
    tickformat="%H:%M:%S"
)

st.plotly_chart(
    water_chart,
    use_container_width=True
)

# ----------------------------
# PUMP ACTIVITY
# ----------------------------
st.subheader("Pump Activity")

pump_on = len(
    df[df["Soil Moisture"] < moisture_threshold]
)

pump_off = len(df) - pump_on

pump_fig = px.bar(
    x=["Pump ON", "Pump OFF"],
    y=[pump_on, pump_off],
    title="Pump Utilization"
)

st.plotly_chart(
    pump_fig,
    use_container_width=True
)

c1, c2 = st.columns(2)

c1.metric(
    "Total Pump Activations",
    pump_on
)

c2.metric(
    "Total Idle States",
    pump_off
)

# ----------------------------
# SENSOR CORRELATION
# ----------------------------

st.subheader(
    "Sensor Correlation"
)

corr_columns = [
    "Soil Moisture",
    "Temperature",
    "Humidity",
    "Water Level"
]

corr_matrix = df[
    corr_columns
].corr()

heatmap = go.Figure(
    data=go.Heatmap(
        z=corr_matrix.values,
        x=corr_matrix.columns,
        y=corr_matrix.columns
    )
)

st.plotly_chart(
    heatmap,
    use_container_width=True
)

# ----------------------------
# RECENT RECORDS
# ----------------------------

st.subheader(
    "Recent Sensor Records"
)

st.dataframe(
    df.tail(25),
    use_container_width=True
)

# ----------------------------
# DOWNLOAD DATA
# ----------------------------

st.subheader(
    "Download Data"
)

csv = df.to_csv(
    index=False
)

st.download_button(
    label="📥 Download CSV",
    data=csv,
    file_name="smart_agriculture_data.csv",
    mime="text/csv"
)

# ----------------------------
# SYSTEM STATUS
# ----------------------------

st.subheader(
    "System Status"
)

if current_pump_status == "ON":

    st.warning(
        "Irrigation System Currently Active"
    )

else:

    st.success(
        "Irrigation System Currently Idle"
    )

# ----------------------------
# FOOTER
# ----------------------------

st.markdown("---")

st.caption(
    "Smart Agriculture Monitoring System | Industry-Level IoT Digital Twin"
)