# 🐾 Pet Industry Quantitative Strategy Project  
# 🐾 宠物行业量化选股策略项目

---

## 📌 Project Overview 项目简介

This project builds a quantitative equity selection strategy focused on the pet industry and related consumer stocks.  
The strategy uses momentum and volatility factors to rank stocks and constructs a portfolio based on top-ranked assets.

本项目构建了一个基于宠物行业及相关消费类股票的量化选股策略。  
通过结合动量因子（Momentum）和波动率因子（Volatility）进行横截面排序，构建投资组合。

---

## 📊 Data Source 数据来源

- Data provider: yfinance  
- Time range: 2018-01-01 to 2024-12-31  

Stocks:
- ZTS (Zoetis)
- IDXX (Idexx Laboratories)
- CHWY (Chewy)
- WOOF (Petco)

Benchmark:
- SPY (S&P 500 ETF)

---

## ⚙️ Strategy Logic 策略逻辑

### 1. Factor Construction 因子构建

Momentum (20-day):  
momentum = (P_t / P_{t-20}) - 1  

Volatility (20-day):  
Standard deviation of daily returns over the past 20 days  

---

### 2. Ranking 排序方法

For each trading day:

- Rank by momentum (descending)
- Rank by volatility (ascending)

Combined score:
score = rank(momentum) + rank(volatility)

Select top N stocks (N = 2)

---

### 3. Portfolio Construction 投资组合

- Equal-weighted portfolio  
- Daily rebalancing  
- Use next-day return to avoid look-ahead bias  

---

## 📈 Backtest Results 回测结果

| Metric | Value |
|--------|--------|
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

## 🚀 Future Improvements 后续优化方向

- Expand stock universe  
- Add transaction cost  
- Improve risk control  
- Add more factors  
- Improve Sharpe ratio  

---

## 🧠 Key Takeaways 项目总结

- Built full pipeline: Data → Factor → Strategy → Backtest → Evaluation  
- Demonstrated factor-based stock selection  
- Identified limitations in risk control  

---

## 👤 Author

Florian  
Master Student in Mathematics & Mechanics  
Université Paris-Saclay