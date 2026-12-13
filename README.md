# Multivariate Demand Forecasting Dashboard

Excel dashboard for a simulated weekly retail dataset (104 weeks).

## Files
- `Multivariate_Demand_Forecasting_Dashboard.xlsx` — workbook with data, correlation matrix, multiple regression, time-series decomposition, moving-average forecast, confidence bands, dashboard, and interpretation.
- `simulated_weekly_retail_data.csv` — source dataset.
- `README.md` — project overview.
- `GITHUB_UPLOAD.md` — publishing instructions.
- `build_dashboard.py` — reproducible data-generation example.

## Variables
Predictors: price index, promotion indicator, marketing spend index, and footfall. Target: weekly demand units.

## Forecast
The Forecast sheet uses an adjustable trailing moving-average window (cell B2; 2–12 weeks) to produce a 12-week forecast. The displayed ±1.96 standard-deviation interval is an illustrative uncertainty band, not a formal model-based prediction interval.

## Important
The dataset is simulated, not actual store data. Replace it with a properly sourced dataset before making real business claims. Correlation does not prove causation. Validate forecasts using a holdout period.
