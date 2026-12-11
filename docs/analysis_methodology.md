# Analysis methodology

## Objective

Use historical trip-level data to understand ride-demand patterns and fare variation. This is descriptive analytics; it does not estimate current Uber demand or pricing.

## Workflow

1. Load the synthetic demo CSV or upload the public Kaggle CSV.
2. Parse pickup timestamps and fare amounts.
3. Exclude records without a valid pickup timestamp or fare for dashboard calculations.
4. Create pickup hour, weekday, month and date fields.
5. Aggregate trip counts and fare statistics by time.
6. Compare fare amounts across pickup hours and passenger-count groups.
7. When valid pickup/drop-off coordinates exist, calculate Haversine straight-line distance.
8. Review missing values and duplicates; export filtered data.

## Metric definitions

- Trip count: number of valid records after date/fare checks and selected filters.
- Total fare amount: sum of fare_amount over selected records.
- Average fare: arithmetic mean of fare_amount.
- Median fare: 50th percentile of fare_amount.
- Estimated distance: Haversine distance between pickup and drop-off coordinates; not road distance.

## Questions to answer on real source data

- Which hours and weekdays have the highest pickup counts?
- How does trip volume vary across months?
- How does average fare vary by hour?
- How do fares compare across passenger-count groups?
- What missing or invalid values need attention?

## Data-quality and interpretation notes

- Confirm currency, time zone, date coverage and definitions in source documentation.
- The included CSV is synthetic and should never be used for empirical conclusions.
- Coordinate-derived straight-line distance is not actual route distance.
- Demand patterns in old NYC data are historical and cannot be presented as current Uber operating patterns.
