import streamlit as st
import yfinance as yf
import numpy as np
import pandas as pd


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

st.subheader(f"Detailed Analysis: {ticker}")
st.caption(f"Market: {market}")

try:
    stock = yf.Ticker(ticker)
    info = stock.info
except Exception:
    info = {}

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
    elif name in ["Revenue Growth", "Profit Margin", "Return on Equity",
                  "Earnings Growth", "Dividend Yield"]:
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

st.divider()
st.header("3. Technical Analysis")

history = stock.history(period="1y", interval="1d")

if not history.empty:
    close = history["Close"]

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

st.divider()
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
if st.button("⬅ Kembali ke Analysis"):
    st.switch_page("pages/2_Analysis.py")
