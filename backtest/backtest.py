import pandas as pd


def backtest_strategy(df: pd.DataFrame, top_n: int = 2):
    df = df.copy()
    df = df.sort_values(["Date", "Ticker"]).reset_index(drop=True)

    df["next_return"] = df.groupby("Ticker")["return"].shift(-1)

    selected = df[df["final_rank"] <= top_n].copy()

    strategy_daily = (
        selected.groupby("Date")["next_return"]
        .mean()
        .reset_index()
        .rename(columns={"next_return": "strategy_return"})
    )

    strategy_daily = strategy_daily.dropna().copy()
    strategy_daily["nav"] = (1 + strategy_daily["strategy_return"]).cumprod()

    return strategy_daily, selected