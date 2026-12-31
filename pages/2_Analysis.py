import numpy as np
import streamlit as st
import yfinance as yf
import pandas as pd
import plotly.graph_objects as go
from plotly.subplots import make_subplots
from datetime import timedelta

st.set_page_config(
    page_title="Supercuan Analysis",
    page_icon="📊",
    layout="wide"
)

st.title("📊 Supercuan Investment Analysis")

# SELECTED TICKER

if "selected_ticker" not in st.session_state:
    st.warning("Belum ada ticker yang dipilih.")
    if st.button("Kembali ke Home"):
        st.switch_page("app.py")
    st.stop()

ticker = st.session_state["selected_ticker"]
market = st.session_state["selected_market"]

st.subheader(f"Analisis {ticker}")
st.caption(f"Market: {market}")

if st.button("← Kembali ke Home"):
    st.switch_page("app.py")

# DOWNLOAD PRICE DATA

with st.spinner("Mengambil data market..."):

    stock = yf.Ticker(ticker)

    history = stock.history(
        period="1y",
        interval="1d",
        auto_adjust=True
    )

if history.empty or len(history) < 2:
    st.error("Data harga tidak tersedia atau belum cukup.")
    st.stop()

history = history.dropna(subset=["Close"])

if len(history) < 2:
    st.error("Data historis belum cukup.")
    st.stop()

# PRICE INFORMATION

latest_price = history["Close"].iloc[-1]
previous_price = history["Close"].iloc[-2]

daily_change = (
    (latest_price - previous_price)
    / previous_price
) * 100

latest_volume = history["Volume"].iloc[-1]

currency = "Rp" if market == "Indonesia - IHSG All Market" else "$"

col1, col2, col3 = st.columns(3)

col1.metric(
    "Harga Terakhir",
    f"{currency}{latest_price:,.2f}"
)

col2.metric(
    "Perubahan Harian",
    f"{daily_change:.2f}%"
)

col3.metric(
    "Volume",
    f"{latest_volume:,.0f}"
)

st.caption(
    "Data terakhir: "
    + history.index[-1].strftime("%Y-%m-%d")
)

# CHART PERIOD

st.divider()
st.subheader("📈 Interactive Technical Chart")

period = st.radio(
    "Pilih Periode Grafik",
    ["1M", "3M", "6M", "1Y"],
    index=3,
    horizontal=True
)

days = {
    "1M": 30,
    "3M": 90,
    "6M": 180,
    "1Y": 365
}

chart_history = history.loc[
    history.index >= (
        history.index[-1] - timedelta(days=days[period])
    )
].copy()

# TECHNICAL INDICATORS

st.divider()
st.subheader("Technical Indicators")

history["MA20"] = history["Close"].rolling(20).mean()
history["MA50"] = history["Close"].rolling(50).mean()
history["MA200"] = history["Close"].rolling(200).mean()

delta = history["Close"].diff()

gain = delta.clip(lower=0)
loss = -delta.clip(upper=0)

avg_gain = gain.rolling(14).mean()
avg_loss = loss.rolling(14).mean()

rs = avg_gain / avg_loss.replace(0, np.nan)

history["RSI"] = 100 - (100 / (1 + rs))

ema12 = history["Close"].ewm(
    span=12,
    adjust=False
).mean()

ema26 = history["Close"].ewm(
    span=26,
    adjust=False
).mean()

history["MACD"] = ema12 - ema26

history["Signal"] = history["MACD"].ewm(
    span=9,
    adjust=False
).mean()

st.write("**Price and Moving Average**")

st.line_chart(
    history[["Close", "MA20", "MA50", "MA200"]]
)

st.write("**MACD**")

st.line_chart(
    history[["MACD", "Signal"]]
)

latest_rsi = history["RSI"].iloc[-1]
latest_macd = history["MACD"].iloc[-1]
latest_signal = history["Signal"].iloc[-1]

col1, col2 = st.columns(2)

col1.metric(
    "RSI (14)",
    f"{latest_rsi:.2f}" if pd.notna(latest_rsi) else "N/A"
)

col2.metric(
    "MACD",
    f"{latest_macd:.2f}"
)

# TECHNICAL SCORE

st.divider()
st.subheader("Technical Signal")

score = 0
valid_signals = 0

if pd.notna(latest_rsi):
    valid_signals += 1
    if latest_rsi < 30:
        score += 1
    elif latest_rsi > 70:
        score -= 1

for ma in ["MA20", "MA50", "MA200"]:
    value = history[ma].iloc[-1]

    if pd.notna(value):
        valid_signals += 1
        score += 1 if latest_price > value else -1

if pd.notna(latest_macd) and pd.notna(latest_signal):
    valid_signals += 1
    score += 1 if latest_macd > latest_signal else -1

if valid_signals < 5:
    st.warning("Data indikator belum cukup untuk menghasilkan sinyal.")
elif score >= 3:
    st.success("BUY - Technical trend bullish")
elif score <= -3:
    st.error("AVOID - Technical trend bearish")
else:
    st.warning("HOLD - Technical signal belum kuat")

st.metric(
    "Technical Score",
    f"{score}/{valid_signals}"
)

# FUNDAMENTAL ANALYSIS

st.divider()
st.subheader("Fundamental Analysis")

info = {}

try:
    info = stock.info
except Exception:
    st.warning("Data fundamental gagal diambil dari Yahoo Finance.")

if market != "US ETFs":

    fundamental_data = {
        "Company Name": info.get("longName", ticker),
        "Market Cap": info.get("marketCap"),
        "P/E Ratio": info.get("trailingPE"),
        "Forward P/E": info.get("forwardPE"),
        "EPS": info.get("trailingEps"),
        "Revenue Growth": info.get("revenueGrowth"),
        "Profit Margin": info.get("profitMargins"),
        "ROE": info.get("returnOnEquity"),
        "Debt to Equity": info.get("debtToEquity"),
        "Dividend Yield": info.get("dividendYield"),
    }

    rows = []

    for name, value in fundamental_data.items():

        if value is None:
            display = "N/A"

        elif name in [
            "Revenue Growth",
            "Profit Margin",
            "ROE",
            "Dividend Yield"
        ]:
            display = f"{value * 100:.2f}%"

        elif name == "Market Cap":
            display = f"{value:,.0f}"

        elif isinstance(value, (int, float)):
            display = f"{value:.2f}"

        else:
            display = str(value)

        rows.append({
            "Metric": name,
            "Value": display
        })

    st.dataframe(
        pd.DataFrame(rows),
        use_container_width=True,
        hide_index=True
    )

# ETF ANALYSIS

else:

    st.subheader("ETF Analysis")

    etf_data = {
        "ETF Name": info.get("longName", ticker),
        "Fund Family": info.get("fundFamily"),
        "Category": info.get("category"),
        "Total Assets": info.get("totalAssets"),
        "Expense Ratio": info.get("annualReportExpenseRatio"),
        "Dividend Yield": info.get("yield"),
        "Beta": info.get("beta3Year"),
        "3-Year Average Return": info.get("threeYearAverageReturn"),
        "5-Year Average Return": info.get("fiveYearAverageReturn"),
    }

    rows = []

    percentage_fields = [
        "Expense Ratio",
        "Dividend Yield",
        "3-Year Average Return",
        "5-Year Average Return"
    ]

    for name, value in etf_data.items():

        if value is None:
            display = "N/A"

        elif name == "Total Assets":
            display = f"${value:,.0f}"

        elif name in percentage_fields:
            display = f"{value * 100:.2f}%"

        elif isinstance(value, (int, float)):
            display = f"{value:.2f}"

        else:
            display = str(value)

        rows.append({
            "Metric": name,
            "Value": display
        })

    st.dataframe(
        pd.DataFrame(rows),
        use_container_width=True,
        hide_index=True
    )

st.caption(
    "Supercuan AI Stock Analyst | Market data provided by Yahoo Finance"
)
