# Portfolio Optimization & Risk Analysis Tool

## 📖 What is this tool?
This is a **Portfolio Allocation** and **Risk Management** engine. 
It uses advanced mathematics (Modern Portfolio Theory) to calculate the "perfect" way to split your money between different stocks to get the maximum return for the lowest possible risk.

**⚠️ IMPORTANT DISTINCTION:**
*   **This is NOT a Trading Indicator** (like RSI, MACD, or SuperTrend). It does not tell you *when* to buy or sell (Timing).
*   **This IS a Portfolio Constructor**. It tells you *how much* to buy of each stock (Allocation).

> **The "Chef" Analogy:**
> *   **Indicators** tell you if the ingredients are fresh right now.
> *   **This Tool** is the Chef that writes the **Recipe**. It figures out that "70% Apple + 30% Google" tastes better (mathematically safer/profitable) than "50% Apple + 50% Google".

---

## 🚀 Features
1.  **Custom Portfolio Optimization (Max Sharpe Ratio)**
    *   Calculates the exact percentage weights for your stocks.
    *   Balances high-reward stocks with stable stocks to smooth out volatility.
2.  **Risk vs. Benchmark Analysis**
    *   Compare your custom portfolio against the **NIFTY 50** index.
    *   Visual "Bell Curve" chart shows if you are taking on more or less risk than the general market.
3.  **Zero-Dependency Setup**
    *   Runs on standard Python libraries (Scipy/Numpy) without requiring complex C++ build tools.

---

## 🛠️ Installation
Requires Python installed. Run this command in your terminal:

```bash
pip install numpy pandas yfinance matplotlib seaborn scipy
```

---

## ▶️ Usage
1.  Navigate to the folder:
    ```bash
    cd PortfolioTool
    ```
2.  Run the script:
    ```bash
    python portfolio_optimizer.py
    ```
3.  **Enter Tickers**: Type stock symbols separated by commas (e.g., `RELIANCE.NS, TCS.NS, INFY.NS`).

---

## 📊 How to Interpret the Results

After running the tool, you will see three key metrics. Here is how to read them:

### 1. Sharpe Ratio (The "Score")
This measures how much profit you get **per unit of risk**. Use this to judge if the portfolio is worth it.
*   **> 3.0 (Excellent)**: Amazing risk-adjusted returns. Rare.
*   **> 2.0 (Very Good)**: You are getting high returns for the risk taken.
*   **> 1.0 (Good)**: Acceptable. The returns justify the volatility.
*   **< 1.0 (Poor)**: You are taking too much risk for too little profit. Consider changing stocks.

### 2. Volatility (The "Bumps")
This measures how wildly your portfolio value swings up and down.
*   **< 15% (Low Risk)**: Very stable (like defensive stocks).
*   **15% - 25% (Medium Risk)**: Standard stock market behavior (similar to Nifty/S&P 500).
*   **> 25% (High Risk)**: Expect big crashes and big moonshots. Aggressive.

### 3. The "Bell Curve" Chart
The final chart compares your portfolio (Blue) to the NIFTY 50 (Black/Gray).
*   **Width of the Curve**:
    *   **Narrow/Tall**: Safe/Stable. Returns are predictable.
    *   **Wide/Flat**: Risky/Volatile. Big swings in both directions.
    *   *If Blue is wider than Black, your portfolio is riskier than the market.*
*   **Center of the Curve**:
    *   If the center represents the average daily return. If it is to the right of 0, that's good!

---

## 📝 Example Tickers to Try
*   **Indian IT (Defensive)**: `TCS.NS, INFY.NS, HCLTECH.NS`
*   **Indian Growth**: `RELIANCE.NS, TATAMOTORS.NS, ADANIENT.NS`
*   **US Tech Giants**: `AAPL, MSFT, NVDA, GOOGL`
*   **Mixed Portfolio**: `RELIANCE.NS, HDFCBANK.NS, AAPL, MSFT`

---

## ⚠️ Disclaimer
*   **Past Performance != Future Results**: Takes historical data to minimize risk mathematically, but markets change.
*   **Educational Purpose**: This tool is for quantitative analysis demonstration and does not constitute financial advice.
