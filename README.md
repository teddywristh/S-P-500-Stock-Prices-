# S&P 500 Stock Prices Analysis (2014-2017)

This project analyzes daily S&P 500 stock prices from 2014 to 2017, including data quality checks, feature engineering, exploratory analysis, visualization, and baseline machine learning.

## Project Structure

```text
S-P-500-Stock-Prices-/
|-- data/
|   |-- S&P 500 Stock Prices 2014-2017.csv
|   `-- cleaned/
|       |-- cleaned_sp500.csv
|       |-- engineered_sp500.csv
|       `-- summary_stats.csv
|-- notebooks/
|   |-- 01_data_understanding.ipynb
|   |-- 02_cleaning.ipynb
|   |-- 03_eda.ipynb
|   |-- 04_visualization.ipynb
|   |-- 05_ml_modeling.ipynb
|   `-- 06_storytelling.ipynb
|-- scripts/
|   |-- data_quality.py
|   |-- build_features.py
|   `-- ml_time_split.py
|-- report/
|   |-- figures/
|   `-- tables/
|-- slides/
|-- requirements.txt
`-- README.md
```

## Reproducible Workflow

1. Install dependencies:

```bash
pip install -r requirements.txt
```

2. Run data quality checks on cleaned data:

```bash
python scripts/data_quality.py
```

3. Rebuild engineered features:

```bash
python scripts/build_features.py
```

4. Run ML benchmark with proper time split:

```bash
python scripts/ml_time_split.py --cutoff 2017-01-01
```

## ML Evaluation Policy

- Train and test are split by absolute date, not by row order.
- Target is `next_return` instead of `next_close` to avoid inflated metrics from price level persistence.
- Baseline comparison is mandatory (`naive_zero_return`).
- Output files:
  - `report/tables/ml_benchmark_timesplit.csv`
  - `report/tables/ml_split_metadata.csv`

## Existing Analysis Assets

- Visual outputs are stored in `report/figures/`.
- Storytelling summary is available in `report/storytelling_summary.txt`.
- Intermediate notebook outputs are retained for presentation flow.

## Notes

- Raw source file is kept unchanged.
- Cleaned and engineered data are versioned under `data/cleaned/`.
- Use notebooks for exploration and scripts for reproducible reruns.
