import numpy as np
import pandas as pd
from pathlib import Path


def add_features(df: pd.DataFrame) -> pd.DataFrame:
    df = df.sort_values(["symbol", "date"]).reset_index(drop=True)
    df["daily_return"] = df.groupby("symbol")["close"].pct_change() * 100.0
    df["price_range"] = df["high"] - df["low"]
    df["ma_7"] = df.groupby("symbol")["close"].transform(lambda x: x.rolling(7, min_periods=1).mean())
    df["ma_30"] = df.groupby("symbol")["close"].transform(lambda x: x.rolling(30, min_periods=1).mean())
    df["volatility_7"] = df.groupby("symbol")["daily_return"].transform(lambda x: x.rolling(7, min_periods=2).std())
    df["next_return"] = df.groupby("symbol")["close"].shift(-1) / df["close"] - 1.0
    df["year"] = df["date"].dt.year
    df["month"] = df["date"].dt.month
    df["quarter"] = df["date"].dt.quarter
    return df


def main() -> None:
    input_path = Path("data/cleaned/cleaned_sp500.csv")
    output_path = Path("data/cleaned/engineered_sp500.csv")

    df = pd.read_csv(input_path, parse_dates=["date"])
    df = add_features(df)
    df.to_csv(output_path, index=False)
    print(f"Saved: {output_path} with shape={df.shape}")


if __name__ == "__main__":
    main()
