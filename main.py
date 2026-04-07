import os
import pandas as pd
import yfinance as yf
import matplotlib.pyplot as plt

from factor.factors import compute_factors
from strategy.rank import rank_factors
from backtest.backtest import backtest_strategy
from evaluation.metrics import evaluate_strategy

# -----------------------------
# 参数设置
# -----------------------------
TICKERS = ["ZTS", "IDXX", "CHWY", "WOOF"]
BENCHMARK = "SPY"

START_DATE = "2018-01-01"
END_DATE = "2024-12-31"

DATA_DIR = "data"
OUTPUT_DIR = "output"

os.makedirs(DATA_DIR, exist_ok=True)
os.makedirs(OUTPUT_DIR, exist_ok=True)

# -----------------------------
# 下载单只股票数据
# -----------------------------
def download_single_ticker(ticker):
    df = yf.download(
        ticker,
        start=START_DATE,
        end=END_DATE,
        progress=False,
        auto_adjust=False
    )

    if df.empty:
        print(f"{ticker} 数据为空")
        return None

    if isinstance(df.columns, pd.MultiIndex):
        df.columns = df.columns.get_level_values(0)

    df = df.reset_index()

    needed_cols = ["Date", "Open", "High", "Low", "Close", "Volume"]
    df = df[needed_cols].copy()
    df["Ticker"] = ticker

    return df

# -----------------------------
# 下载全部股票数据
# -----------------------------
def download_data():
    all_data = []

    for ticker in TICKERS:
        print(f"正在下载 {ticker}...")
        df = download_single_ticker(ticker)

        if df is None:
            continue

        df.to_csv(f"{DATA_DIR}/{ticker}.csv", index=False)
        all_data.append(df)

    if len(all_data) == 0:
        raise ValueError("没有成功下载任何股票数据，请检查网络或股票代码。")

    combined = pd.concat(all_data, ignore_index=True)
    combined = combined.sort_values(["Ticker", "Date"]).reset_index(drop=True)
    combined.to_csv(f"{DATA_DIR}/all_data.csv", index=False)

    return combined

# -----------------------------
# 下载基准（SPY）
# -----------------------------
def download_benchmark():
    df = yf.download(
        BENCHMARK,
        start=START_DATE,
        end=END_DATE,
        progress=False,
        auto_adjust=False
    )

    if df.empty:
        raise ValueError("Benchmark 数据下载失败。")

    if isinstance(df.columns, pd.MultiIndex):
        df.columns = df.columns.get_level_values(0)

    df = df.reset_index()
    df = df[["Date", "Close"]].copy()

    df["benchmark_return"] = df["Close"].pct_change()
    df["benchmark_nav"] = (1 + df["benchmark_return"]).cumprod()

    return df

# -----------------------------
# 画价格图
# -----------------------------
def plot_price_data(df):
    plt.figure(figsize=(12, 6))

    for ticker in df["Ticker"].unique():
        sub = df[df["Ticker"] == ticker]
        plt.plot(sub["Date"], sub["Close"], label=ticker)

    plt.legend()
    plt.title("Stock Prices")
    plt.xlabel("Date")
    plt.ylabel("Close Price")
    plt.tight_layout()
    plt.savefig(f"{OUTPUT_DIR}/price.png", dpi=300)
    plt.show()

# -----------------------------
# 画策略 vs 基准
# -----------------------------
def plot_strategy_nav(strategy_df, benchmark_df):
    plt.figure(figsize=(12, 6))

    plt.plot(strategy_df["Date"], strategy_df["nav"], label="Strategy")
    plt.plot(benchmark_df["Date"], benchmark_df["benchmark_nav"], label="SPY")

    plt.title("Strategy vs Benchmark")
    plt.xlabel("Date")
    plt.ylabel("NAV")
    plt.legend()
    plt.tight_layout()
    plt.savefig(f"{OUTPUT_DIR}/strategy_vs_benchmark.png", dpi=300)
    plt.show()

# -----------------------------
# 主程序
# -----------------------------
if __name__ == "__main__":
    df = download_data()
    benchmark_df = download_benchmark()

    df = compute_factors(df)
    df = rank_factors(df)

    strategy_df, selected_df = backtest_strategy(df, top_n=2)
    metrics, drawdown = evaluate_strategy(strategy_df)

    df.to_csv(f"{DATA_DIR}/all_data_with_factors.csv", index=False)
    selected_df.to_csv(f"{DATA_DIR}/selected_stocks.csv", index=False)
    strategy_df.to_csv(f"{DATA_DIR}/strategy_results.csv", index=False)

    print("\n策略绩效：")
    for k, v in metrics.items():
        print(f"{k}: {v:.4f}" if v is not None else f"{k}: None")

    print("\n每日选中的股票（前几行）：")
    print(
        selected_df[
            ["Date", "Ticker", "momentum_20", "volatility_20", "score", "final_rank"]
        ].head(20)
    )

    plot_price_data(df)
    plot_strategy_nav(strategy_df, benchmark_df)

    print("\n运行完成。")
    print("已生成文件：")
    print(f"1. {DATA_DIR}/all_data.csv")
    print(f"2. {DATA_DIR}/all_data_with_factors.csv")
    print(f"3. {DATA_DIR}/selected_stocks.csv")
    print(f"4. {DATA_DIR}/strategy_results.csv")
    print(f"5. {OUTPUT_DIR}/price.png")
    print(f"6. {OUTPUT_DIR}/strategy_vs_benchmark.png")