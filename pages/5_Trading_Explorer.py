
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
# CUSTOM DESIGN
# ==============================

st.markdown("""
<style>

.block-container {
    padding-top: 2rem;
    padding-bottom: 2rem;
}

.main-header {
    text-align: center;
    padding: 15px 0 25px;
}

.main-title {
    font-size: 38px;
    font-weight: 800;
    letter-spacing: -1px;
}

.main-subtitle {
    font-size: 14px;
    opacity: 0.65;
}

.section-title {
    font-size: 21px;
    font-weight: 750;
    margin: 15px 0;
}

.scanner-card {
    border: 1px solid rgba(128,128,128,0.25);
    border-radius: 12px;
    padding: 18px;
    min-height: 125px;
    margin-bottom: 10px;
}

.scanner-card h3 {
    margin: 0 0 8px 0;
    font-size: 17px;
}

.scanner-card p {
    margin: 0;
    font-size: 13px;
    opacity: 0.65;
}

.card-icon {
    font-size: 25px;
    margin-bottom: 8px;
}

</style>
""", unsafe_allow_html=True)


# ==============================
# HEADER
# ==============================

st.markdown("""
<div class="main-header">
    <div class="main-title">⚡ Trading Explorer</div>
    <div style="font-size:17px;font-weight:600;margin-top:7px;">
        Intelligent Trading Analysis
    </div>
    <div class="main-subtitle">
        AI-Powered Trading Analysis & Market Monitoring
    </div>
</div>
""", unsafe_allow_html=True)

st.divider()


# ==============================
# MARKET & INSTRUMENT SELECTION
# ==============================

col_market, col_instrument = st.columns([1, 1])

with col_market:

    st.markdown(
        '<div class="section-title">🌎 Market Selection</div>',
        unsafe_allow_html=True
    )

    market = st.selectbox(
        "Select Trading Market",
        [
            "US Stocks",
            "US ETFs",
            "Indonesia Stocks"
        ],
        key="trading_market"
    )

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
        f"Available instruments: {len(available_tickers):,} tickers"
    )


with col_instrument:

    st.markdown(
        '<div class="section-title">🔎 Instrument Search</div>',
        unsafe_allow_html=True
    )

    ticker = st.selectbox(
        "Search or select instrument",
        options=[""] + available_tickers,
        index=0,
        placeholder="Search ticker: NVDA, VOO, BBCA.JK",
        key="trading_ticker"
    )


if ticker:

    st.session_state["trading_selected_ticker"] = ticker
    st.session_state["trading_selected_market"] = market

    st.success(
        f"Selected: {ticker} | {market}"
    )


st.divider()


# ==============================
# MARKET SCANNER CARDS
# ==============================

st.markdown(
    '<div class="section-title">📊 Market Scanner</div>',
    unsafe_allow_html=True
)

col1, col2 = st.columns(2)

with col1:

    st.markdown("""
    <div class="scanner-card">
        <div class="card-icon">🟢</div>
        <h3>Bullish Momentum</h3>
        <p>Find instruments with positive price momentum and strong uptrends.</p>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("""
    <div class="scanner-card">
        <div class="card-icon">🔵</div>
        <h3>Near Breakout</h3>
        <p>Find instruments approaching important resistance levels.</p>
    </div>
    """, unsafe_allow_html=True)

with col2:

    st.markdown("""
    <div class="scanner-card">
        <div class="card-icon">🔴</div>
        <h3>Bearish Momentum</h3>
        <p>Find instruments showing negative momentum and downtrends.</p>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("""
    <div class="scanner-card">
        <div class="card-icon">🟠</div>
        <h3>Oversold</h3>
        <p>Find instruments with potentially oversold technical conditions.</p>
    </div>
    """, unsafe_allow_html=True)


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

    df["MA20"] = close.rolling(20).mean()
    df["MA50"] = close.rolling(50).mean()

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

    df["Resistance20"] = (
        close.shift(1).rolling(20).max()
    )

    df["Support20"] = (
        close.shift(1).rolling(20).min()
    )

    return df.dropna(
        subset=[
            "MA20",
            "MA50",
            "RSI",
            "Resistance20",
            "Support20"
        ]
    )


# ==============================
# TRADING SIGNAL CLASSIFICATION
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

    if rsi < 30:

        return (
            "OVERSOLD",
            "Harga menunjukkan kondisi jenuh jual.",
            distance
        )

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
# RUN ANALYSIS
# ==============================

st.divider()

st.markdown(
    '<div class="section-title">📈 Technical Analysis</div>',
    unsafe_allow_html=True
)

if ticker:

    if st.button(
        "🚀 Run Technical Analysis",
        type="primary",
        use_container_width=True
    ):

        with st.spinner(f"Analyzing {ticker}..."):

            raw_data = load_trading_data(ticker)

            if raw_data is None:

                st.error(
                    "Price data unavailable or insufficient."
                )

            else:

                analysis = calculate_indicators(raw_data)

                if analysis.empty:

                    st.error(
                        "Insufficient data for technical analysis."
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
# ANALYSIS RESULTS
# ==============================

result = st.session_state.get(
    "trading_scan_result"
)

if result:

    if (
        result["ticker"] == ticker
        and result["market"] == market
    ):

        st.divider()

        st.subheader("📊 Analysis Results")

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
            f"Last update: {result['date']}"
        )

        st.subheader("💵 Price Information")

        st.metric(
            "Latest Price",
            f"{result['price']:,.2f}"
        )

        st.subheader("📈 Technical Indicators")

        col1, col2, col3 = st.columns(3)

        col1.metric("RSI (14)", f"{result['rsi']:.2f}")
        col2.metric("MA20", f"{result['ma20']:,.2f}")
        col3.metric("MA50", f"{result['ma50']:,.2f}")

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
# NEXT DEVELOPMENT
# ==============================

st.divider()

st.markdown(
    '<div class="section-title">🚀 Next Development</div>',
    unsafe_allow_html=True
)

col1, col2 = st.columns(2)

with col1:

    st.info(
        "📊 Trading Signal\n\n"
        "BUY / SELL / WAIT"
    )

with col2:

    st.info(
        "🛡️ Risk Management\n\n"
        "Entry Price / Stop Loss / Take Profit / Risk-Reward"
    )
