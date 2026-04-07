import pandas as pd


def evaluate_strategy(strategy_df: pd.DataFrame):
    strategy_df = strategy_df.copy()

    annual_return = strategy_df["nav"].iloc[-1] ** (252 / len(strategy_df)) - 1
    annual_vol = strategy_df["strategy_return"].std() * (252 ** 0.5)
    sharpe = annual_return / annual_vol if annual_vol != 0 else None

    rolling_max = strategy_df["nav"].cummax()
    drawdown = strategy_df["nav"] / rolling_max - 1
    max_drawdown = drawdown.min()

    result = {
        "Annual Return": annual_return,
        "Annual Volatility": annual_vol,
        "Sharpe Ratio": sharpe,
        "Max Drawdown": max_drawdown
    }

    return result, drawdown