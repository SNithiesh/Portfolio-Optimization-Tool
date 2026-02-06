"""
PORTFOLIO OPTIMIZATION TOOL (Zero-Dependency Version)
=====================================================

This tool allows you to:
1. Select a custom list of stocks.
2. Optimize the portfolio weights to maximize the Sharpe Ratio.
   (Uses scipy.optimize instead of PyPortfolioOpt to avoid installation errors).
3. Visualize the portfolio's return distribution vs NIFTY 50.

REQUIREMENTS:
-------------
pip install yfinance pandas numpy matplotlib seaborn scipy
"""

import numpy as np
import pandas as pd
import yfinance as yf
import matplotlib.pyplot as plt
import seaborn as sns
from scipy.optimize import minimize
from scipy import stats

# Set plotting style
sns.set_style("darkgrid")

def get_user_tickers():
    """
    Presents options to the user and gets a list of tickers.
    """
    print("\n" + "="*50)
    print(" STEP 1: SELECT ASSETS")
    print("="*50)
    print("Select stocks for your portfolio. Examples:\n")
    
    sectors = {
        "Technology (US)": ["AAPL", "MSFT", "GOOGL", "NVDA", "TSLA", "AMD"],
        "Finance (US)": ["JPM", "BAC", "V", "MA"],
        "Indian Tech": ["INFY.NS", "TCS.NS", "HCLTECH.NS"],
        "Indian Bank": ["HDFCBANK.NS", "SBIN.NS", "ICICIBANK.NS"],
        "Indian Infra": ["RELIANCE.NS", "LT.NS"]
    }
    
    for sector, tickers in sectors.items():
        print(f"  > {sector:<15}: {', '.join(tickers)}")
        
    print("\n[?] Enter tickers separated by commas (e.g., AAPL, MSFT, GOOGL)")
    print("    Or press ENTER for a default demo portfolio.")
    
    user_input = input("\n> Your selection: ").strip()
    
    if not user_input:
        print("\nUsing default demo portfolio (US Tech)...")
        return ["AAPL", "MSFT", "GOOGL", "AMZN", "NVDA"]
    
    tickers = [t.strip().upper() for t in user_input.split(",") if t.strip()]
    
    if len(tickers) < 2:
        print("[!] Optimization requires at least 2 assets. Adding MSFT.")
        tickers.append("MSFT")
        
    return list(set(tickers))

def download_data(tickers, start_date="2022-01-01"):
    """
    Downloads historical close prices.
    """
    print(f"\n[+] Downloading data for: {tickers}")
    try:
        data = yf.download(tickers, start=start_date)["Close"]
    except Exception as e:
        print(f"[!] Error downloading data: {e}")
        return pd.DataFrame()
    
    if isinstance(data, pd.Series):
        data = data.to_frame()
        
    # Drop columns with all NaNs (failed downloads)
    data.dropna(axis=1, how='all', inplace=True)
    # Drop rows with any NaNs
    data.dropna(inplace=True)
    
    if data.empty:
        print("[!] No valid data found. Check tickers.")
        
    return data

def get_portfolio_metrics(weights, mean_returns, cov_matrix, risk_free_rate=0.0):
    """
    Calculates portfolio return, volatility, and Sharpe ratio.
    """
    returns = np.sum(mean_returns * weights) * 252
    volatility = np.sqrt(np.dot(weights.T, np.dot(cov_matrix, weights))) * np.sqrt(252)
    sharpe = (returns - risk_free_rate) / volatility
    return returns, volatility, sharpe

def negative_sharpe(weights, mean_returns, cov_matrix, risk_free_rate=0.0):
    """
    Objective function for minimization (negative Sharpe).
    """
    r, v, s = get_portfolio_metrics(weights, mean_returns, cov_matrix, risk_free_rate)
    return -s

def optimize_portfolio(df):
    """
    Performs Max Sharpe optimization using Scipy.
    """
    print("\n" + "="*50)
    print(" STEP 2: PORTFOLIO OPTIMIZATION (Max Sharpe)")
    print("="*50)
    
    # Calculate returns
    returns = df.pct_change().dropna()
    mean_returns = returns.mean()
    cov_matrix = returns.cov()
    num_assets = len(mean_returns)
    tickers = df.columns.tolist()

    # Constraints and Bounds
    # 1. Sum of weights must be 1
    constraints = ({'type': 'eq', 'fun': lambda x: np.sum(x) - 1})
    # 2. Weights must be between 0 and 1 (no shorting)
    bounds = tuple((0, 1) for _ in range(num_assets))
    
    # Initial Guess (Equal weights)
    init_guess = num_assets * [1. / num_assets,]

    print("Running optimization algorithm...")
    result = minimize(negative_sharpe, init_guess, 
                     args=(mean_returns, cov_matrix),
                     method='SLSQP', bounds=bounds, constraints=constraints)
    
    optimized_weights = result.x
    
    # Show results
    print("\nOPTIMIZED WEIGHTS:")
    print("-" * 20)
    
    weight_dict = {}
    for i, ticker in enumerate(tickers):
        w = optimized_weights[i]
        weight_dict[ticker] = w
        if w > 0.001: # Filter out tiny weights
            print(f"{ticker:<10}: {w:.4f} ({w*100:.1f}%)")
            
    p_ret, p_vol, p_sharpe = get_portfolio_metrics(optimized_weights, mean_returns, cov_matrix)
    
    print("\nEXPECTED PERFORMANCE (Annualized):")
    print(f"Return: {p_ret:.1%}")
    print(f"Risk (Vol): {p_vol:.1%}")
    print(f"Sharpe Ratio: {p_sharpe:.2f}")

    print_interpretation(p_sharpe, p_vol, p_ret)
    
    return optimized_weights

def print_interpretation(sharpe, vol, ret):
    """
    Prints a plain-English interpretation of the portfolio metrics with ranges.
    """
    print("\n" + "-"*50)
    print(" INTERPRETATION OF RESULTS")
    print("-" * 50)
    
    # 1. Sharpe Ratio Interpretation
    print(f"1. SHARPE RATIO: {sharpe:.2f}")
    if sharpe >= 3.0:
        print("   -> EXCELLENT: Exceptional risk-adjusted returns.")
    elif sharpe >= 2.0:
        print("   -> VERY GOOD: High returns for the risk taken.")
    elif sharpe >= 1.0:
        print("   -> GOOD: Acceptable; returns justify the risk.")
    else:
        print("   -> POOR: Returns likely do not justify the volatility.")
        
    print("   [Reference Range: >1.0 is Good, >2.0 is Very Good, >3.0 is Excellent]")

    # 2. Volatility Interpretation
    print(f"\n2. VOLATILITY (RISK): {vol:.1%}")
    if vol < 0.15: # <15%
        print("   -> LOW RISK: Stable, similar to bonds or defensive stocks.")
    elif vol < 0.25: # 15-25%
        print("   -> MEDIUM RISK: Typical for a diversified stock portfolio (like S&P 500/Nifty).")
    else:
        print("   -> HIGH RISK: Aggressive growth profile; expect larger swings.")
        
    print("   [Reference Range: <15% Conservative, 15-25% Moderate, >25% Aggressive]")

    # 3. Return Interpretation
    print(f"\n3. EXPECTED RETURN (Annualized): {ret:.1%}")
    print("   -> This is the math-predicted average yearly return based on recent history.")
    print("   -> Note: Past performance minimizes risk mathematically but does not guarantee future profit.")

def analyze_portfolio():
    tickers = get_user_tickers()
    
    # 1. Get Stock Data
    start_date = "2023-01-01"
    df = download_data(tickers, start_date)
    if df.empty: return

    # 2. Optimize
    weights = optimize_portfolio(df)
    
    # 3. Calculate Portfolio History
    # returns -> (N_days, N_assets)
    # weights -> (N_assets,)
    daily_returns = df.pct_change().dropna()
    portfolio_returns = daily_returns.dot(weights)

    # 4. Benchmark (Nifty 50)
    print("\n" + "="*50)
    print(" STEP 3: BENCHMARK COMPARISON (NIFTY 50 Bell Curve)")
    print("="*50)
    print("Downloading Nifty 50 data...")
    
    try:
        nifty = yf.download("^NSEI", start=start_date)["Close"]
        if isinstance(nifty, pd.DataFrame):
             if "^NSEI" in nifty.columns: nifty = nifty["^NSEI"]
             else: nifty = nifty.iloc[:, 0]
             
        nifty_returns = nifty.pct_change().dropna()
        
        # Align dates
        common = portfolio_returns.index.intersection(nifty_returns.index)
        portfolio_returns = portfolio_returns.loc[common]
        nifty_returns = nifty_returns.loc[common]
        
    except Exception as e:
        print(f"Warning: Could not download Nifty 50 data ({e}). Skipping comparison.")
        nifty_returns = None

    # 5. Visuals
    plt.figure(figsize=(12, 6))
    
    # Plot Portfolio
    sns.histplot(portfolio_returns, kde=True, bins=50, 
                 color="dodgerblue", label="My Optimized Portfolio", 
                 stat="density", alpha=0.6, element="step")
    
    # Plot Benchmark
    if nifty_returns is not None:
        sns.histplot(nifty_returns, kde=True, bins=50, 
                     color="gray", label="NIFTY 50 Benchmark", 
                     stat="density", alpha=0.3)

        # Plot Normal Distributions (Bell Curves)
        x = np.linspace(portfolio_returns.min(), portfolio_returns.max(), 100)
        
        # Portfolio Fit
        mu_p, std_p = stats.norm.fit(portfolio_returns)
        plt.plot(x, stats.norm.pdf(x, mu_p, std_p), 'b--', lw=2, label="Portfolio Normal Fit")
        
        # Nifty Fit
        mu_n, std_n = stats.norm.fit(nifty_returns)
        plt.plot(x, stats.norm.pdf(x, mu_n, std_n), 'k:', lw=2, label="Nifty Normal Fit")

    plt.title("Risk Analysis: Portfolio vs Benchmark (Bell Curve)", fontsize=14)
    plt.xlabel("Daily Return")
    plt.ylabel("Density")
    plt.legend()
    plt.show()

if __name__ == "__main__":
    try:
        analyze_portfolio()
    except KeyboardInterrupt:
        print("\nExiting...")
