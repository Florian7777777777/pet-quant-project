# 🐶 Pet Industry Quant Strategy Project  
宠物行业量化选股策略项目  

---

## 👤 Author 作者
XUE Florian  

MSc Mathematics & Mechanics  
Université Paris-Saclay  

---

## 📌 Project Overview 项目简介

This project builds a simple quantitative trading strategy based on:

- Momentum factor (20-day return)
- Volatility factor (20-day risk)

The strategy selects top-ranked stocks daily and constructs a portfolio.

本项目基于动量和波动率构建一个简单的量化选股策略，
每日选择评分最高的股票进行组合投资，并进行回测分析。

---

## ⚙️ Strategy Logic 策略逻辑

### 1. Factor Construction 因子构建

- **Momentum (动量因子)**  
  20-day return:
  
  momentum_20 = pct_change(close, 20)

- **Volatility (波动率因子)**  
  20-day rolling std of returns:
  
  volatility_20 = rolling_std(return, 20)

---

### 2. Ranking 排序逻辑

- Higher momentum → better  
- Lower volatility → better  

Final score:

score = rank(momentum_20) - rank(volatility_20)

---

### 3. Portfolio Construction 投资组合

- Equal-weighted portfolio  
- Daily rebalancing  
- Use next-day return (avoid look-ahead bias)

---

## 📊 Backtest Results 回测结果

| Metric | Value |
|------|------|
| Annual Return | ~10.7% |
| Annual Volatility | ~31.4% |
| Sharpe Ratio | ~0.34 |
| Max Drawdown | ~-47.7% |

---

## 📉 Strategy vs Benchmark 策略对比

The strategy is compared against SPY (S&P 500 ETF):

- Outperforms during certain periods  
- Experiences higher drawdown  
- Indicates factor effectiveness but limited stability  

Generated figure:  

output/strategy_vs_benchmark.png

---

## 📁 Project Structure 项目结构

pet_quant_project/
├── factor/
│   └── factors.py
├── strategy/
│   └── rank.py
├── backtest/
│   └── backtest.py
├── evaluation/
│   └── metrics.py
├── data/
├── output/
├── main.py
└── README.md

---

## ▶️ How to Run 如何运行

pip install pandas yfinance matplotlib  
python main.py  

---

## 🚀 Future Improvements 未来优化方向

- Add more factors (RSI, MACD, volume)  
- Use machine learning models  
- Expand stock universe  
- Improve risk control  

---

## ⭐ Notes

This is a beginner-level quantitative project for learning and demonstration purposes.