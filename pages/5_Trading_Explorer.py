
import streamlit as st
import yfinance as yf
import pandas as pd
import numpy as np


# ==============================
# PAGE CONFIGURATION
# ==============================

st.set_page_config(
    page_title="Trading Explorer - Beunta Market AI",
    page_icon="⚡",
    layout="wide"
)


# ==============================
# HEADER
# ==============================

st.markdown("""
<div style="text-align:center; padding:20px 10px 25px;">
    <div style="font-size:36px; font-weight:800;">
        ⚡ Trading Explorer
    </div>
    <div style="font-size:14px; opacity:0.7; margin-top:6px;">
        AI-Powered Trading Analysis & Market Monitoring
    </div>
</div>
""", unsafe_allow_html=True)

st.divider()


# ==============================
# MARKET SELECTION
# ==============================

st.subheader("🌎 Select Trading Market")

market = st.selectbox(
    "Pilih Market",
    [
        "US Stocks",
        "US ETFs",
        "Indonesia Stocks"
    ],
    key="trading_market"
)


# ==============================
# TICKER DATABASE
# ==============================

if market == "US Stocks":

    available_tickers = st.session_state.get(
        "us_stocks_database", []
    )

elif market == "US ETFs":

    available_tickers = st.session_state.get(
        "us_etfs_database", []
    )

else:

    available_tickers = st.session_state.get(
        "indo_stocks_database", []
    )


st.caption(
    f"Total ticker tersedia: {len(available_tickers):,}"
)

st.caption(f"Market: {market}")


# ==============================
# TICKER SELECTION
# ==============================

ticker = st.selectbox(
    "Cari atau pilih ticker",
    options=[""] + available_tickers,
    index=0,
    placeholder="Contoh NVDA, VOO, BBCA.JK",
    key="trading_ticker"
)


# ==============================
# TECHNICAL ANALYSIS ENGINE
# ==============================

@st.cache_data(ttl=900)
def load_trading_data(symbol):

    try:

        data = yf.download(
            symbol,
            period="6mo",
            interval="1d",
            auto_adjust=True,
            progress=False
        )

        if data.empty:
            return None

        if isinstance(data.columns, pd.MultiIndex):
            data.columns = data.columns.get_level_values(0)

        data = data.dropna(subset=["Close"])

        if len(data) < 50:
            return None

        return data

    except Exception:
        return None


def calculate_indicators(data):

    df = data.copy()

    close = df["Close"]

    # Moving Average
    df["MA20"] = close.rolling(20).mean()
    df["MA50"] = close.rolling(50).mean()

    # RSI 14
    delta = close.diff()

    gain = delta.clip(lower=0)
    loss = -delta.clip(upper=0)

    avg_gain = gain.ewm(
        alpha=1/14,
        min_periods=14,
        adjust=False
    ).mean()

    avg_loss = loss.ewm(
        alpha=1/14,
        min_periods=14,
        adjust=False
    ).mean()

    rs = avg_gain / avg_loss.replace(0, np.nan)

    df["RSI"] = 100 - (100 / (1 + rs))

    df.loc[
        (avg_loss == 0) & (avg_gain > 0),
        "RSI"
    ] = 100

    df.loc[
        (avg_loss == 0) & (avg_gain == 0),
        "RSI"
    ] = 50

    # 20-day resistance (exclude current candle)
    df["Resistance20"] = (
        close.shift(1).rolling(20).max()
    )

    # 20-day support (exclude current candle)
    df["Support20"] = (
        close.shift(1).rolling(20).min()
    )

    return df.dropna(
        subset=["MA20", "MA50", "RSI", "Resistance20", "Support20"]
    )


# ==============================
# TRADING SCANNER ENGINE
# ==============================

def classify_market_signal(row):

    price = float(row["Close"])
    ma20 = float(row["MA20"])
    ma50 = float(row["MA50"])
    rsi = float(row["RSI"])
    resistance = float(row["Resistance20"])

    distance = (
        (resistance - price) / resistance * 100
        if resistance > 0 else np.nan
    )

    # Oversold
    if rsi < 30:

        return (
            "OVERSOLD",
            "Harga menunjukkan kondisi jenuh jual.",
            distance
        )

    # Near Breakout
    if (
        price <= resistance
        and distance <= 3
        and price > ma20
    ):

        return (
            "NEAR BREAKOUT",
            "Harga mendekati resistance 20 hari.",
            distance
        )

    # Bullish Momentum
    if (
        price > ma20
        and ma20 > ma50
        and 50 <= rsi <= 70
    ):

        return (
            "BULLISH MOMENTUM",
            "Harga di atas MA20 dan MA50 dengan momentum positif.",
            distance
        )

    # Bearish Momentum
    if (
        price < ma20
        and ma20 < ma50
        and rsi < 50
    ):

        return (
            "BEARISH MOMENTUM",
            "Harga di bawah MA20 dan MA50 dengan momentum negatif.",
            distance
        )

    return (
        "WAIT / NEUTRAL",
        "Belum ada kondisi teknikal yang memenuhi kategori scanner.",
        distance
    )


# ==============================
# TRADING SCANNER
# ==============================

st.divider()

st.subheader("🔎 Trading Scanner")

st.caption(
    "Analisis momentum, breakout, dan kondisi oversold berdasarkan indikator teknikal."
)

if ticker:

    st.info(f"Instrumen terpilih: {ticker} | Market: {market}")

    if st.button(
        "🚀 Run Trading Scanner",
        type="primary",
        use_container_width=True
    ):

        with st.spinner(
            f"Menganalisis {ticker}..."
        ):

            raw_data = load_trading_data(ticker)

            if raw_data is None:

                st.error(
                    "Data harga tidak tersedia atau jumlah data belum mencukupi."
                )

            else:

                analysis = calculate_indicators(raw_data)

                if analysis.empty:

                    st.error(
                        "Data teknikal belum mencukupi untuk analisis."
                    )

                else:

                    latest = analysis.iloc[-1]

                    signal, explanation, distance = (
                        classify_market_signal(latest)
                    )

                    st.session_state["trading_scan_result"] = {
                        "ticker": ticker,
                        "market": market,
                        "signal": signal,
                        "explanation": explanation,
                        "price": float(latest["Close"]),
                        "rsi": float(latest["RSI"]),
                        "ma20": float(latest["MA20"]),
                        "ma50": float(latest["MA50"]),
                        "resistance": float(latest["Resistance20"]),
                        "support": float(latest["Support20"]),
                        "distance": distance,
                        "date": str(analysis.index[-1].date())
                    }


# ==============================
# SCANNER RESULTS
# ==============================

result = st.session_state.get(
    "trading_scan_result"
)

if result:

    if result["ticker"] == ticker and result["market"] == market:

        st.divider()

        st.subheader("📊 Scanner Results")

        signal = result["signal"]

        if signal == "BULLISH MOMENTUM":
            st.success(f"🟢 {signal}")

        elif signal == "BEARISH MOMENTUM":
            st.error(f"🔴 {signal}")

        elif signal == "OVERSOLD":
            st.warning(f"🟠 {signal}")

        elif signal == "NEAR BREAKOUT":
            st.info(f"🔵 {signal}")

        else:
            st.warning(f"⚪ {signal}")

        st.write(result["explanation"])

        st.caption(
            f"Ticker: {result['ticker']} | "
            f"Market: {result['market']} | "
            f"Data terakhir: {result['date']}"
        )

        # Price
        st.subheader("💵 Price Information")

        st.metric(
            "Latest Price",
            f"{result['price']:,.2f}"
        )

        # Technical indicators
        st.subheader("📈 Technical Indicators")

        col1, col2, col3 = st.columns(3)

        col1.metric(
            "RSI (14)",
            f"{result['rsi']:.2f}"
        )

        col2.metric(
            "MA20",
            f"{result['ma20']:,.2f}"
        )

        col3.metric(
            "MA50",
            f"{result['ma50']:,.2f}"
        )

        # Support and Resistance
        st.subheader("🎯 Support & Resistance")

        col1, col2, col3 = st.columns(3)

        col1.metric(
            "Resistance 20D",
            f"{result['resistance']:,.2f}"
        )

        col2.metric(
            "Support 20D",
            f"{result['support']:,.2f}"
        )

        col3.metric(
            "Distance to Resistance",
            (
                f"{result['distance']:.2f}%"
                if not np.isnan(result["distance"])
                else "N/A"
            )
        )


# ==============================
# FUTURE DEVELOPMENT
# ==============================

st.divider()

st.subheader("📌 Next Development")

st.info(
    "Trading Signal (BUY / SELL / WAIT) dan "
    "Risk Management (Entry Price, Stop Loss, "
    "Take Profit, Risk/Reward Ratio) "
    "akan ditambahkan pada tahap berikutnya."
)
