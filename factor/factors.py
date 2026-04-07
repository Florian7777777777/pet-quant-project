import pandas as pd


def compute_factors(df: pd.DataFrame) -> pd.DataFrame:
    df = df.copy()
    df = df.sort_values(["Ticker", "Date"]).reset_index(drop=True)

    df["return"] = df.groupby("Ticker")["Close"].pct_change()
    df["momentum_20"] = df.groupby("Ticker")["Close"].pct_change(20)
    df["volatility_20"] = (
        df.groupby("Ticker")["return"]
        .rolling(20)
        .std()
        .reset_index(level=0, drop=True)
    )

    return df