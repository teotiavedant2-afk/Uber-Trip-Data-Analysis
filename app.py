from io import BytesIO
from pathlib import Path
import math
import pandas as pd
import plotly.express as px
import streamlit as st

st.set_page_config(page_title="Uber Trips | Mobility Analytics", page_icon="🚕", layout="wide")
DATA_PATH = Path(__file__).parent / "data" / "uber_trips_demo.csv"

st.title("Uber Trip Data Analysis")
st.caption("Explore ride demand, fare patterns, passenger counts and pickup activity.")

ALIASES = {
    "fare": ["fare_amount", "fare", "total_amount"],
    "datetime": ["pickup_datetime", "pickup_date", "date_time", "start_date"],
    "passengers": ["passenger_count", "passengers"],
    "pickup_lat": ["pickup_latitude", "pickup_lat", "start_lat"],
    "pickup_lon": ["pickup_longitude", "pickup_lon", "start_lon"],
    "drop_lat": ["dropoff_latitude", "dropoff_lat", "end_lat"],
    "drop_lon": ["dropoff_longitude", "dropoff_lon", "end_lon"],
}

def find_col(columns, names):
    lookup = {str(c).strip().lower(): c for c in columns}
    return next((lookup[n] for n in names if n in lookup), None)

@st.cache_data(show_spinner=False)
def read_csv(data):
    return pd.read_csv(BytesIO(data))

def haversine_km(lat1, lon1, lat2, lon2):
    radius = 6371.0
    p1, p2 = math.radians(lat1), math.radians(lat2)
    dp, dl = math.radians(lat2-lat1), math.radians(lon2-lon1)
    a = math.sin(dp/2)**2 + math.cos(p1)*math.cos(p2)*math.sin(dl/2)**2
    return 2 * radius * math.asin(math.sqrt(a))

with st.sidebar:
    st.header("Data source")
    uploaded = st.file_uploader("Upload Uber trips CSV", type=["csv"])
    if uploaded:
        try:
            raw = read_csv(uploaded.getvalue())
            source = "Uploaded CSV"
        except Exception as exc:
            st.error(f"Could not read CSV: {exc}")
            st.stop()
    elif DATA_PATH.exists():
        raw = pd.read_csv(DATA_PATH)
        source = "Synthetic demonstration sample"
    else:
        st.info("Upload a CSV to begin. See README for the Kaggle dataset link.")
        st.stop()
    st.caption(f"Source: {source}")
    st.caption(f"{len(raw):,} rows · {len(raw.columns):,} columns")

if raw.empty:
    st.error("The CSV has no rows.")
    st.stop()

raw.columns = [str(c).strip() for c in raw.columns]
fare_col = find_col(raw.columns, ALIASES["fare"])
date_col = find_col(raw.columns, ALIASES["datetime"])
if fare_col is None or date_col is None:
    st.error("Required fields not detected. CSV needs fare_amount and pickup_datetime (or equivalent) columns.")
    st.write("Available columns:", list(raw.columns))
    st.stop()

df = raw.copy()
df[date_col] = pd.to_datetime(df[date_col], errors="coerce", utc=True)
df[fare_col] = pd.to_numeric(df[fare_col], errors="coerce")
df = df.dropna(subset=[date_col, fare_col])
df = df[df[fare_col] >= 0]
if df.empty:
    st.error("No valid records remain after date and fare checks.")
    st.stop()

df["pickup_hour"] = df[date_col].dt.hour
df["pickup_day"] = df[date_col].dt.day_name()
df["pickup_month"] = df[date_col].dt.strftime("%Y-%m")
df["pickup_date_only"] = df[date_col].dt.date
passenger_col = find_col(df.columns, ALIASES["passengers"])
if passenger_col:
    df[passenger_col] = pd.to_numeric(df[passenger_col], errors="coerce")

with st.sidebar:
    st.header("Filters")
    min_date, max_date = df[date_col].min().date(), df[date_col].max().date()
    date_range = st.date_input("Pickup date range", value=(min_date, max_date), min_value=min_date, max_value=max_date)
    filtered = df.copy()
    if isinstance(date_range, (tuple, list)) and len(date_range) == 2:
        start, end = date_range
        filtered = filtered[(filtered[date_col].dt.date >= start) & (filtered[date_col].dt.date <= end)]
    if passenger_col and filtered[passenger_col].notna().any():
        options = sorted(filtered[passenger_col].dropna().unique().tolist())
        selected = st.multiselect("Passenger count", options, default=options)
        filtered = filtered[filtered[passenger_col].isin(selected)]

if filtered.empty:
    st.warning("No rides match the selected filters.")
    st.stop()

trips = len(filtered)
revenue = filtered[fare_col].sum()
avg_fare = filtered[fare_col].mean()
median_fare = filtered[fare_col].median()
k1, k2, k3, k4 = st.columns(4)
k1.metric("Trips analysed", f"{trips:,}")
k2.metric("Total fare amount", f"${revenue:,.2f}")
k3.metric("Average fare", f"${avg_fare:,.2f}")
k4.metric("Median fare", f"${median_fare:,.2f}")

demand_tab, fare_tab, quality_tab = st.tabs(["Demand patterns", "Fare analysis", "Data quality & export"])
with demand_tab:
    a, b = st.columns(2)
    with a:
        st.subheader("Trips by pickup hour")
        hourly = filtered.groupby("pickup_hour").size().reindex(range(24), fill_value=0).rename("Trips").reset_index()
        st.plotly_chart(px.bar(hourly, x="pickup_hour", y="Trips", labels={"pickup_hour": "Hour of day"}), use_container_width=True)
    with b:
        st.subheader("Trips by weekday")
        order = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]
        daily = filtered.groupby("pickup_day").size().reindex(order, fill_value=0).rename("Trips").reset_index()
        st.plotly_chart(px.bar(daily, x="pickup_day", y="Trips", category_orders={"pickup_day": order}), use_container_width=True)
    st.subheader("Monthly pickup trend")
    monthly = filtered.groupby("pickup_month").size().rename("Trips").reset_index()
    st.plotly_chart(px.line(monthly, x="pickup_month", y="Trips", markers=True), use_container_width=True)

with fare_tab:
    a, b = st.columns(2)
    with a:
        st.subheader("Fare distribution")
        st.plotly_chart(px.histogram(filtered, x=fare_col, nbins=35, labels={fare_col: "Fare amount"}), use_container_width=True)
    with b:
        st.subheader("Average fare by pickup hour")
        hourly_fare = filtered.groupby("pickup_hour")[fare_col].mean().rename("Average fare").reset_index()
        st.plotly_chart(px.line(hourly_fare, x="pickup_hour", y="Average fare", markers=True), use_container_width=True)
    if passenger_col:
        st.subheader("Fare by passenger count")
        summary = filtered.groupby(passenger_col)[fare_col].agg(["count", "mean"]).reset_index()
        summary = summary.rename(columns={"count": "Trips", "mean": "Average fare"})
        st.plotly_chart(px.bar(summary, x=passenger_col, y="Average fare", hover_data=["Trips"]), use_container_width=True)

    pickup_lat = find_col(filtered.columns, ALIASES["pickup_lat"])
    pickup_lon = find_col(filtered.columns, ALIASES["pickup_lon"])
    drop_lat = find_col(filtered.columns, ALIASES["drop_lat"])
    drop_lon = find_col(filtered.columns, ALIASES["drop_lon"])
    if all([pickup_lat, pickup_lon, drop_lat, drop_lon]):
        st.subheader("Estimated straight-line distance")
        coords = filtered[[pickup_lat, pickup_lon, drop_lat, drop_lon]].apply(pd.to_numeric, errors="coerce").dropna()
        coords = coords[coords[pickup_lat].between(-90, 90) & coords[drop_lat].between(-90, 90)
                        & coords[pickup_lon].between(-180, 180) & coords[drop_lon].between(-180, 180)].copy()
        if not coords.empty:
            coords["estimated_distance_km"] = coords.apply(
                lambda r: haversine_km(r[pickup_lat], r[pickup_lon], r[drop_lat], r[drop_lon]), axis=1
            )
            coords = coords[coords["estimated_distance_km"].between(0.1, 150)]
            if not coords.empty:
                st.metric("Median estimated distance", f"{coords['estimated_distance_km'].median():.2f} km")
                st.caption("Coordinate-based straight-line distance is not road or metered distance.")

with quality_tab:
    st.subheader("Data quality overview")
    missing = filtered.isna().sum().rename("Missing values").to_frame()
    missing["Missing (%)"] = (missing["Missing values"] / len(filtered) * 100).round(2)
    st.dataframe(missing.sort_values("Missing (%)", ascending=False), use_container_width=True)
    st.metric("Duplicate rows", f"{int(filtered.duplicated().sum()):,}")
    st.subheader("Filtered records")
    st.dataframe(filtered.head(100), use_container_width=True, hide_index=True)
    st.download_button("Download filtered rides (CSV)", data=filtered.to_csv(index=False).encode("utf-8"),
                       file_name="uber_trips_filtered.csv", mime="text/csv")

st.divider()
st.caption("Educational portfolio analysis. The included sample is synthetic. Validate currency, time zone, date range and source definitions before interpreting results.")
