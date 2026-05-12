import argparse
import numpy as np
import pandas as pd
from pathlib import Path
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler


def evaluate(y_true: pd.Series, y_pred: np.ndarray) -> dict:
    return {
        "mae": float(mean_absolute_error(y_true, y_pred)),
        "rmse": float(np.sqrt(mean_squared_error(y_true, y_pred))),
        "r2": float(r2_score(y_true, y_pred)),
    }


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--cutoff", default="2017-01-01", help="Train data before this date, test from this date onward")
    args = parser.parse_args()

    input_path = Path("data/cleaned/engineered_sp500.csv")
    output_dir = Path("report/tables")
    output_dir.mkdir(parents=True, exist_ok=True)

    df = pd.read_csv(input_path, parse_dates=["date"])
    feature_cols = ["close", "volume", "daily_return", "ma_7", "ma_30", "volatility_7", "price_range"]
    target_col = "next_return"

    model_df = df[["symbol", "date", target_col] + feature_cols].dropna().copy()
    cutoff = pd.Timestamp(args.cutoff)

    train = model_df[model_df["date"] < cutoff]
    test = model_df[model_df["date"] >= cutoff]

    if train.empty or test.empty:
        raise ValueError("Train or test split is empty. Adjust cutoff date.")

    X_train = train[feature_cols]
    y_train = train[target_col]
    X_test = test[feature_cols]
    y_test = test[target_col]

    pipe = Pipeline([
        ("scaler", StandardScaler()),
        ("model", LinearRegression()),
    ])
    pipe.fit(X_train, y_train)
    pred = pipe.predict(X_test)

    # Baseline: predict next return = 0 (equivalent to next close ~= current close)
    baseline_pred = np.zeros(len(y_test), dtype=float)

    model_metrics = evaluate(y_test, pred)
    baseline_metrics = evaluate(y_test, baseline_pred)

    rows = [
        {"model": "linear_regression", **model_metrics},
        {"model": "naive_zero_return", **baseline_metrics},
    ]
    result_df = pd.DataFrame(rows)
    result_df["mae_improvement_vs_baseline_pct"] = (
        (baseline_metrics["mae"] - result_df["mae"]) / baseline_metrics["mae"] * 100.0
    )

    meta = pd.DataFrame([
        {
            "cutoff": cutoff.date().isoformat(),
            "train_rows": len(train),
            "test_rows": len(test),
            "train_start": train["date"].min().date().isoformat(),
            "train_end": train["date"].max().date().isoformat(),
            "test_start": test["date"].min().date().isoformat(),
            "test_end": test["date"].max().date().isoformat(),
            "train_symbols": int(train["symbol"].nunique()),
            "test_symbols": int(test["symbol"].nunique()),
        }
    ])

    result_path = output_dir / "ml_benchmark_timesplit.csv"
    meta_path = output_dir / "ml_split_metadata.csv"
    result_df.to_csv(result_path, index=False)
    meta.to_csv(meta_path, index=False)

    print("Saved:", result_path)
    print(result_df.to_string(index=False))
    print("Saved:", meta_path)
    print(meta.to_string(index=False))


if __name__ == "__main__":
    main()
