
import streamlit as st
import yfinance as yf
import numpy as np
import pandas as pd

from scoring_engine import (
    generate_analysis,
    ETF_WEIGHTS,
    STOCK_WEIGHTS
)

st.set_page_config(
    page_title="Supercuan Detailed Analysis",
    page_icon="📊",
    layout="wide"
)

st.title("📊 Supercuan AI Detailed Analysis")

if "selected_ticker" not in st.session_state:
    st.warning("Belum ada ticker yang dipilih.")
    if st.button("Kembali ke Analysis"):
        st.switch_page("pages/2_Analysis.py")
    st.stop()

ticker = st.session_state["selected_ticker"]
market = st.session_state["selected_market"]
is_etf = market == "US ETFs"

st.subheader(f"Detailed Analysis: {ticker}")
st.caption(f"Market: {market}")

# =========================================================
# GET YAHOO FINANCE DATA
# =========================================================

try:
    stock = yf.Ticker(ticker)
    info = stock.info

    if not isinstance(info, dict):
        info = {}

    history = stock.history(period="1y", interval="1d")

except Exception:
    info = {}
    history = pd.DataFrame()
    stock = None

# =========================================================
# INVESTMENT DATA
# =========================================================

st.divider()
st.subheader("Investment Data")

col1, col2 = st.columns(2)

with col1:
    st.write("**Ticker:**", ticker)
    st.write("**Market:**", market)

with col2:
    st.write("**Company / ETF:**", info.get("longName", ticker))
    st.write(
        "**Current Price:**",
        info.get("currentPrice", info.get("regularMarketPrice", "N/A"))
    )

# =========================================================
# ETF ANALYSIS
# =========================================================

if is_etf:

    st.divider()
    st.header("1. ETF Investment Analysis")

    etf_scoring_data = {
        "expenseRatio": info.get("netExpenseRatio"),
        "totalAssets": info.get("totalAssets"),
        "threeYearReturn": info.get("threeYearAverageReturn"),
        "fiveYearReturn": info.get("fiveYearAverageReturn"),
        "beta": info.get("beta3Year")
    }

    # Same scoring engine as Page 2
    analysis_result = generate_analysis(
        ticker=ticker,
        market=market,
        info=info,
        history=history,
        etf_data=etf_scoring_data
    )

    overall = analysis_result["overall_score"]
    recommendation = analysis_result["recommendation"]
    confidence = analysis_result["confidence"]
    scores = analysis_result["scores"]

    st.subheader("Supercuan AI ETF Recommendation")

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric(
            "Overall Score",
            f"{overall:.2f}/100" if overall is not None else "N/A"
        )

    with col2:
        st.metric("Recommendation", recommendation)

    with col3:
        st.metric("Confidence", confidence)

    st.info(analysis_result["reason"])

    # ETF component scoring
    st.subheader("ETF Scoring Breakdown")

    available_weight = sum(
        ETF_WEIGHTS.get(name, 0)
        for name, score in scores.items()
        if score is not None
    )

    scoring_rows = []

    for name, score in scores.items():

        weight = ETF_WEIGHTS.get(name, 0)

        contribution = (
            score * weight / available_weight
            if score is not None and available_weight > 0
            else None
        )

        scoring_rows.append({
            "Scoring Component": name,
            "Score": f"{score:.2f}" if score is not None else "N/A",
            "Weight": f"{weight:.2f}%",
            "Weighted Contribution": (
                f"{contribution:.2f}"
                if contribution is not None else "N/A"
            )
        })

    st.dataframe(
        scoring_rows,
        use_container_width=True,
        hide_index=True
    )

    st.caption(
        "Bobot yang tidak memiliki data akan dikeluarkan, "
        "dan bobot komponen tersedia akan dinormalisasi."
    )

    # ETF fundamental information
    st.subheader("ETF Quality & Performance Data")

    expense = info.get("netExpenseRatio")
    aum = info.get("totalAssets")
    three_year = info.get("threeYearAverageReturn")
    five_year = info.get("fiveYearAverageReturn")
    beta = info.get("beta3Year")
    dividend_yield = info.get("yield")

    ath = info.get("allTimeHigh")

    current_price = info.get(
        "currentPrice",
        info.get("regularMarketPrice")
    )

    drawdown = None

    if ath and current_price and ath > 0:
        drawdown = (current_price / ath - 1) * 100

    etf_metrics = [
        {
            "Metric": "Expense Ratio",
            "Value": f"{expense:.2f}%" if expense is not None else "N/A"
        },
        {
            "Metric": "Assets Under Management",
            "Value": f"${aum:,.0f}" if aum is not None else "N/A"
        },
        {
            "Metric": "3-Year Average Return",
            "Value": f"{three_year * 100:.2f}%"
            if three_year is not None else "N/A"
        },
        {
            "Metric": "5-Year Average Return",
            "Value": f"{five_year * 100:.2f}%"
            if five_year is not None else "N/A"
        },
        {
            "Metric": "3-Year Beta",
            "Value": f"{beta:.2f}" if beta is not None else "N/A"
        },
        {
            "Metric": "Dividend Yield",
            "Value": f"{dividend_yield * 100:.2f}%"
            if dividend_yield is not None else "N/A"
        },
        {
            "Metric": "All-Time High",
            "Value": f"${ath:,.2f}" if ath is not None else "N/A"
        },
        {
            "Metric": "Current Price vs ATH",
            "Value": f"{drawdown:.2f}%"
            if drawdown is not None else "N/A"
        }
    ]

    st.dataframe(
        etf_metrics,
        use_container_width=True,
        hide_index=True
    )

    st.caption(
        "Dividend Yield ditampilkan sebagai informasi dan "
        "tidak dimasukkan ke dalam ETF scoring."
    )

# =========================================================
# STOCK ANALYSIS
# =========================================================

else:
    # Same scoring engine as Page 2
    analysis_result = generate_analysis(
        ticker=ticker,
        market=market,
        info=info,
        history=history
    )

    scores = analysis_result["scores"]
    st.divider()
    st.header("1. Fundamental Analysis")

    fundamental_metrics = {
        "Market Cap": info.get("marketCap"),
        "Revenue Growth": info.get("revenueGrowth"),
        "Profit Margin": info.get("profitMargins"),
        "Return on Equity": info.get("returnOnEquity"),
        "Debt to Equity": info.get("debtToEquity"),
        "Earnings Growth": info.get("earningsGrowth"),
        "Current Ratio": info.get("currentRatio"),
        "Dividend Yield": info.get("dividendYield")
    }

    fundamental_rows = []

    for name, value in fundamental_metrics.items():

        if value is None:
            display = "N/A"

        elif name in [
            "Revenue Growth",
            "Profit Margin",
            "Return on Equity",
            "Earnings Growth",
            "Dividend Yield"
        ]:
            display = f"{value * 100:.2f}%"

        else:
            display = f"{value:,.2f}"

        fundamental_rows.append({
            "Metric": name,
            "Value": display
        })

    st.dataframe(
        fundamental_rows,
        use_container_width=True,
        hide_index=True
    )

    st.header("2. Valuation Analysis")

    valuation_metrics = {
        "Trailing P/E": info.get("trailingPE"),
        "Forward P/E": info.get("forwardPE"),
        "Price to Book": info.get("priceToBook"),
        "Price to Sales": info.get("priceToSalesTrailing12Months"),
        "EV / EBITDA": info.get("enterpriseToEbitda"),
        "PEG Ratio": info.get("trailingPegRatio")
    }

    valuation_rows = []

    for name, value in valuation_metrics.items():
        valuation_rows.append({
            "Metric": name,
            "Value": f"{value:,.2f}" if value is not None else "N/A"
        })

    st.dataframe(
        valuation_rows,
        use_container_width=True,
        hide_index=True
    )

# =========================================================
# TECHNICAL ANALYSIS
# =========================================================

st.divider()
st.header("3. Technical Analysis")

if not history.empty:

    close = history["Close"].dropna()

    ma20 = close.rolling(20).mean().iloc[-1]
    ma50 = close.rolling(50).mean().iloc[-1]
    ma200 = close.rolling(200).mean().iloc[-1]

    delta = close.diff()

    gain = delta.clip(lower=0).rolling(14).mean()
    loss = -delta.clip(upper=0).rolling(14).mean()

    rs = gain / loss.replace(0, np.nan)
    rsi = (100 - (100 / (1 + rs))).iloc[-1]

    ema12 = close.ewm(span=12, adjust=False).mean()
    ema26 = close.ewm(span=26, adjust=False).mean()

    macd = ema12 - ema26
    signal = macd.ewm(span=9, adjust=False).mean()

    technical_metrics = {
        "Current Price": close.iloc[-1],
        "MA20": ma20,
        "MA50": ma50,
        "MA200": ma200,
        "RSI (14)": rsi,
        "MACD": macd.iloc[-1],
        "MACD Signal": signal.iloc[-1]
    }

    technical_rows = []

    for name, value in technical_metrics.items():

        technical_rows.append({
            "Indicator": name,
            "Value": f"{value:,.2f}" if pd.notna(value) else "N/A"
        })

    st.dataframe(
        technical_rows,
        use_container_width=True,
        hide_index=True
    )

else:
    st.warning("Data teknikal tidak tersedia.")

# =========================================================
# ANALYST SENTIMENT - STOCKS ONLY
# =========================================================

if not is_etf:

    st.divider()
    st.header("4. Analyst Sentiment")

    recommendation_mean = info.get("recommendationMean")
    analyst_count = info.get("numberOfAnalystOpinions")
    recommendation_key = info.get("recommendationKey", "N/A")

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric(
            "Analyst Recommendation",
            str(recommendation_key).replace("_", " ").title()
        )

    with col2:
        st.metric(
            "Number of Analysts",
            analyst_count if analyst_count is not None else "N/A"
        )

    with col3:
        st.metric(
            "Recommendation Mean",
            f"{recommendation_mean:.2f}"
            if recommendation_mean is not None else "N/A"
        )

    st.caption(
        "Recommendation Mean: 1 = Strong Buy, 5 = Strong Sell"
    )

    # =========================================================
# RISK ASSESSMENT - STOCKS ONLY
# =========================================================

if not is_etf:

    st.divider()
    st.header("5. Risk Assessment")

    risk_score = scores.get("Risk Assessment")

    if risk_score is not None:

        st.metric(
            "Risk Assessment Score",
            f"{risk_score:.2f}/100"
        )

        if risk_score >= 85:
            st.success("Low Risk - Relatively favorable risk profile.")

        elif risk_score >= 65:
            st.info("Moderate Risk - Risk remains manageable.")

        elif risk_score >= 50:
            st.warning("Elevated Risk - Consider carefully before investing.")

        else:
            st.error("High Risk - Risk profile is unfavorable.")

    else:
        st.warning("Risk Assessment data is not available.")

# =========================================================
# BACK BUTTON
# =========================================================

st.divider()

if st.button("⬅ Kembali ke Analysis"):
    st.switch_page("pages/2_Analysis.py")
