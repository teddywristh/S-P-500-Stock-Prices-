import pandas as pd
from pathlib import Path

CRITICAL_COLS = ["symbol", "date", "close"]
NUMERIC_COLS = ["open", "high", "low", "close", "volume"]


def load_data(path: Path) -> pd.DataFrame:
    df = pd.read_csv(path)
    df["date"] = pd.to_datetime(df["date"], errors="coerce")
    for col in NUMERIC_COLS:
        df[col] = pd.to_numeric(df[col], errors="coerce")
    return df


def quality_report(df: pd.DataFrame) -> dict:
    report = {}
    report["rows"] = int(len(df))
    report["symbols"] = int(df["symbol"].nunique())
    report["duplicate_symbol_date"] = int(df.duplicated(subset=["symbol", "date"]).sum())
    report["missing_critical"] = int(df[CRITICAL_COLS].isna().any(axis=1).sum())

    invalid_high_low = (df["high"] < df["low"]).sum()
    invalid_high = ((df["high"] < df["open"]) | (df["high"] < df["close"])) .sum()
    invalid_low = ((df["low"] > df["open"]) | (df["low"] > df["close"])) .sum()
    non_positive_price = ((df[["open", "high", "low", "close"]] <= 0).any(axis=1)).sum()
    non_positive_volume = (df["volume"] <= 0).sum()

    report["invalid_high_low"] = int(invalid_high_low)
    report["invalid_high"] = int(invalid_high)
    report["invalid_low"] = int(invalid_low)
    report["non_positive_price"] = int(non_positive_price)
    report["non_positive_volume"] = int(non_positive_volume)
    report["total_issues"] = int(
        invalid_high_low + invalid_high + invalid_low + non_positive_price + non_positive_volume
    )
    return report


def assert_quality(report: dict) -> None:
    assert report["duplicate_symbol_date"] == 0, "Duplicate (symbol,date) found"
    assert report["missing_critical"] == 0, "Missing values in critical columns"
    # Keep OHLC and price anomalies as warnings in the report so the pipeline can continue.


def main() -> None:
    input_path = Path("data/cleaned/cleaned_sp500.csv")
    output_path = Path("report/tables/data_quality_report.csv")
    output_path.parent.mkdir(parents=True, exist_ok=True)

    df = load_data(input_path)
    report = quality_report(df)
    assert_quality(report)

    pd.DataFrame([report]).to_csv(output_path, index=False)
    print("Data quality checks passed.")
    if report["total_issues"] > 0:
        print(
            "Warning: non-critical data integrity issues found "
            f"(total={report['total_issues']}). See CSV report for details."
        )
    print(f"Saved: {output_path}")


if __name__ == "__main__":
    main()
