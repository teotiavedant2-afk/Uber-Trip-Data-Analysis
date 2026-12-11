# Uber Trip Data Analysis Dashboard

**A portfolio project using Python, Pandas, Plotly, Streamlit and SQL to analyse ride demand and fare patterns.**

The dashboard explores when rides are requested, how fare amounts vary, and how pickup activity changes over time.

> **Data transparency:** the CSV bundled with this project is a synthetic demonstration sample. It is not a Kaggle download and must not be described as real Uber observations. Upload the public dataset through the dashboard to conduct actual analysis.

## Project highlights

- KPI cards for trip volume, total fare, average fare and median fare.
- Demand analysis by hour, weekday and month.
- Fare distribution and average fare by pickup hour.
- Passenger-count comparisons when the field is available.
- Estimated straight-line distance when pickup/drop-off coordinates exist.
- Date and passenger filters.
- Missing-value and duplicate checks, data preview and CSV export.
- SQL queries for business questions and reporting.

## Run locally

Requires Python 3.9 or newer.

```bash
python -m venv .venv
```

**Windows**
```powershell
.venv\Scripts\activate
```

**macOS / Linux**
```bash
source .venv/bin/activate
```

Install and launch:

```bash
pip install -r requirements.txt
streamlit run app.py
```

The bundled demonstration CSV loads automatically. Upload another CSV from the dashboard sidebar to analyse it.

## Dataset

Suggested public source: [Uber Fares Dataset — Kaggle (yasserh)](https://www.kaggle.com/datasets/yasserh/uber-fares-dataset).

The classic fare dataset commonly contains:
- key: trip record identifier
- fare_amount: fare amount
- pickup_datetime: pickup timestamp
- passenger_count: passenger count
- pickup_longitude / pickup_latitude: pickup coordinates
- dropoff_longitude / dropoff_latitude: drop-off coordinates

Download the CSV from Kaggle, check its current licence and terms, then upload it into the dashboard. The third-party raw file is not redistributed here.

## Analysis workflow

1. Load the bundled sample or upload a CSV.
2. Parse pickup timestamps and fare values.
3. Exclude rows with invalid timestamps or fares from the dashboard calculations.
4. Create pickup hour, weekday and month fields.
5. Aggregate trip counts and fare statistics by time period.
6. Compare fare amounts across passenger-count groups and estimate straight-line distance when coordinates exist.
7. Review missing values and duplicates; export filtered records.

SQL examples are in [sql/analysis.sql](sql/analysis.sql). Methodology and metric definitions are in [docs/analysis_methodology.md](docs/analysis_methodology.md).

## Business questions

- What are the busiest pickup hours and weekdays in the selected data?
- How does trip volume change month to month?
- How does average fare vary by pickup hour?
- How do fares differ by passenger count?
- What data-quality issues should be addressed before reporting?

## Tools demonstrated

| Tool | Application |
|---|---|
| Python | Data preparation and analysis |
| Pandas | Cleaning, datetime features and aggregation |
| Plotly | Interactive visualisations |
| Streamlit | Dashboard, filters and exports |
| SQL | KPI and time-based analysis |

## Limitations

- The included sample is synthetic and exists only to demonstrate the dashboard.
- Do not claim specific business findings until you upload and analyse the source dataset.
- Confirm currency, time zone, date coverage and field definitions in the source documentation.
- Straight-line distance from coordinates is not actual road distance.
- Old NYC trip data describes historical activity, not current Uber operations.

## Author

**Vedant Teotia**  
B.Tech, Environmental Engineering — Delhi Technological University  
Portfolio focus: Data Analytics | Python | SQL | Dashboarding
