import pandas as pd


def rank_factors(df: pd.DataFrame) -> pd.DataFrame:
    df = df.copy()

    df["mom_rank"] = df.groupby("Date")["momentum_20"].rank(
        ascending=False,
        method="min"
    )

    df["vol_rank"] = df.groupby("Date")["volatility_20"].rank(
        ascending=True,
        method="min"
    )

    df["score"] = df["mom_rank"] + df["vol_rank"]

    df["final_rank"] = df.groupby("Date")["score"].rank(
        ascending=True,
        method="min"
    )

    return df