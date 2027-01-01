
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
    padding-top: 1.5rem;
    padding-bottom: 2rem;
}

.main-header {
    text-align: center;
    padding: 10px 0 20px;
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
    margin: 12px 0;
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
# MARKET SELECTION
# ==============================

col_market, col_info = st.columns([1, 1])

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


with col_info:

    st.markdown(
        '<div class="section-title">📊 Market Information</div>',
        unsafe_allow_html=True
    )

    st.metric(
        "Available Instruments",
        f"{len(available_tickers):,}"
    )


st.divider()


# ==============================
# MARKET DATA ENGINE
# ==============================

@st.cache_data(ttl=3600, show_spinner=False)
def download_market_data(tickers):

    all_data = []

    batch_size = 100

    for start in range(0, len(tickers), batch_size):

        batch = tickers[start:start + batch_size]

        try:

            raw = yf.download(
                tickers=batch,
                period="1y",
                interval="1d",
                auto_adjust=True,
                group_by="ticker",
                threads=True,
                progress=False
            )

            if raw is None or raw.empty:
                continue

            if not isinstance(raw.columns, pd.MultiIndex):

                if len(batch) == 1:

                    symbol = batch[0]

                    if "Close" in raw.columns:

                        raw = pd.concat(
                            {symbol: raw},
                            axis=1
                        )

                    else:
                        continue

                else:
                    continue

            for symbol in batch:

                try:

                    if symbol in raw.columns.get_level_values(0):

                        df = raw[symbol].copy()

                    elif symbol in raw.columns.get_level_values(1):

                        df = raw.xs(
                            symbol,
                            axis=1,
                            level=1
                        ).copy()

                    else:
                        continue

                    if not {"Close", "Volume"}.issubset(df.columns):
                        continue

                    df = df[["Close", "Volume"]].dropna()

                    if len(df) < 22:
                        continue

                    close = df["Close"].astype(float)
                    volume = df["Volume"].astype(float)

                    price = float(close.iloc[-1])

                    if price <= 0:
                        continue

                    dollar_volume = close * volume

                    avg_volume_20 = float(
                        volume.tail(20).mean()
                    )

                    avg_dollar_volume_20 = float(
                        dollar_volume.tail(20).mean()
                    )

                    latest_volume = float(volume.iloc[-1])

                    latest_dollar_volume = float(
                        dollar_volume.iloc[-1]
                    )

                    def period_return(days):

                        if len(close) <= days:
                            return np.nan

                        previous = float(close.iloc[-days - 1])

                        if previous <= 0:
                            return np.nan

                        return (
                            price / previous - 1
                        ) * 100

                    daily = period_return(1)
                    weekly = period_return(5)
                    monthly = period_return(21)
                    yearly = period_return(252)

                    ma20 = float(
                        close.tail(20).mean()
                    )

                    ma50 = (
                        float(close.tail(50).mean())
                        if len(close) >= 50
                        else np.nan
                    )

                    ma200 = (
                        float(close.tail(200).mean())
                        if len(close) >= 200
                        else np.nan
                    )

                    # RSI 14

                    delta = close.diff()

                    gain = delta.clip(lower=0)
                    loss = -delta.clip(upper=0)

                    avg_gain = gain.ewm(
                        alpha=1 / 14,
                        min_periods=14,
                        adjust=False
                    ).mean()

                    avg_loss = loss.ewm(
                        alpha=1 / 14,
                        min_periods=14,
                        adjust=False
                    ).mean()

                    rs = (
                        avg_gain /
                        avg_loss.replace(0, np.nan)
                    )

                    rsi_series = 100 - (
                        100 / (1 + rs)
                    )

                    if (
                        avg_loss.iloc[-1] == 0
                        and avg_gain.iloc[-1] > 0
                    ):
                        rsi = 100.0

                    elif (
                        avg_loss.iloc[-1] == 0
                        and avg_gain.iloc[-1] == 0
                    ):
                        rsi = 50.0

                    else:
                        rsi = float(rsi_series.iloc[-1])

                    # FORECAST SCORE

                    ret_3m = period_return(63)
                    ret_6m = period_return(126)

                    if np.isnan(ret_3m):
                        ret_3m = monthly

                    if np.isnan(ret_6m):
                        ret_6m = ret_3m

                    forecast_score = (
                        monthly * 0.40
                        + ret_3m * 0.35
                        + ret_6m * 0.25
                    )

                    if price > ma20:
                        forecast_score += 5

                    if not np.isnan(ma50) and ma20 > ma50:
                        forecast_score += 5

                    if (
                        not np.isnan(ma200)
                        and price > ma200
                    ):
                        forecast_score += 5

                    if 45 <= rsi <= 70:
                        forecast_score += 5

                    bullish_conditions = sum([
                        price > ma20,
                        not np.isnan(ma50) and ma20 > ma50,
                        not np.isnan(ma200) and price > ma200,
                        45 <= rsi <= 70,
                        monthly > 0
                    ])

                    confidence = bullish_conditions * 20

                    if bullish_conditions >= 4:
                        forecast = "BULLISH"

                    elif bullish_conditions == 3:
                        forecast = "NEUTRAL"

                    else:
                        forecast = "BEARISH"

                    all_data.append({

                        "Ticker": symbol,
                        "Price": price,

                        "Volume": latest_volume,
                        "Dollar Volume": latest_dollar_volume,

                        "Avg Volume 20D": avg_volume_20,
                        "Avg Dollar Volume 20D": avg_dollar_volume_20,

                        "Daily": daily,
                        "Weekly": weekly,
                        "Monthly": monthly,
                        "Yearly": yearly,

                        "RSI": rsi,
                        "MA20": ma20,
                        "MA50": ma50,

                        "Forecast": forecast,
                        "Forecast Score": forecast_score,
                        "Confidence": confidence

                    })

                except Exception:
                    continue

        except Exception:
            continue

    return pd.DataFrame(all_data)


# ==============================
# DISPLAY FORMATTERS
# ==============================

def format_price(value):

    if pd.isna(value):
        return "N/A"

    return f"{value:,.2f}"


def format_volume(value):

    if pd.isna(value):
        return "N/A"

    return f"{value:,.0f}"


def format_money(value):

    if pd.isna(value):
        return "N/A"

    return f"${value:,.0f}"


def format_percent(value):

    if pd.isna(value):
        return "N/A"

    return f"{value:+.2f}%"


# ==============================
# RUN MARKET SCAN
# ==============================

st.markdown(
    '<div class="section-title">🔍 Market Scanner</div>',
    unsafe_allow_html=True
)

if not available_tickers:

    st.warning(
        "No tickers found in the selected market database."
    )

else:

    if st.button(
        "🚀 Run Market Analysis",
        type="primary",
        use_container_width=True
    ):

        with st.spinner(
            f"Scanning {len(available_tickers):,} tickers in {market}..."
        ):

            market_data = download_market_data(
                tuple(available_tickers)
            )

            if market_data.empty:

                st.error(
                    "Unable to retrieve market data. "
                    "Please try again later."
                )

            else:

                st.session_state["trading_market_data"] = (
                    market_data
                )

                st.session_state["trading_market_scanned"] = market

                st.success(
                    f"Successfully analyzed "
                    f"{len(market_data):,} tickers."
                )


# ==============================
# LOAD SCAN RESULTS
# ==============================

data = st.session_state.get(
    "trading_market_data"
)

scanned_market = st.session_state.get(
    "trading_market_scanned"
)

if (
    data is not None
    and not data.empty
    and scanned_market == market
):

    st.caption(
        f"Market: {market} | "
        f"Analyzed instruments: {len(data):,}"
    )

    # ==============================
    # 1. LIQUIDITY MONITOR
    # ==============================

    st.divider()

    st.markdown(
        '<div class="section-title">💧 1. Liquidity Monitor</div>',
        unsafe_allow_html=True
    )

    st.caption(
        "Top 20 most liquid tickers based on average Dollar Volume (20D)."
    )

    liquidity = (
        data.sort_values(
            "Avg Dollar Volume 20D",
            ascending=False
        )
        .head(20)
        .copy()
    )

    liquidity_display = pd.DataFrame({

        "Ticker": liquidity["Ticker"],
        "Price": liquidity["Price"].map(format_price),
        "Latest Volume": liquidity["Volume"].map(format_volume),
        "Dollar Volume": liquidity["Dollar Volume"].map(format_money),
        "Avg Volume 20D": liquidity["Avg Volume 20D"].map(format_volume),
        "Avg Dollar Volume 20D": liquidity["Avg Dollar Volume 20D"].map(format_money)

    })

    st.dataframe(
        liquidity_display,
        use_container_width=True,
        hide_index=True
    )


    # ==============================
    # 2. PERFORMANCE MONITOR
    # ==============================

    st.divider()

    st.markdown(
        '<div class="section-title">📊 2. Performance Monitor</div>',
        unsafe_allow_html=True
    )

    col_period, col_type = st.columns(2)

    with col_period:

        selected_period = st.selectbox(
            "Select Performance Period",
            [
                "Daily",
                "Weekly",
                "Monthly",
                "Yearly"
            ],
            key="trading_performance_period"
        )

    with col_type:

        performance_type = st.selectbox(
            "Select Performance Category",
            [
                "Top Gainers",
                "Top Losers"
            ],
            key="trading_performance_type"
        )

    if performance_type == "Top Gainers":

        performance = (
            data.sort_values(
                selected_period,
                ascending=False
            )
            .head(20)
            .copy()
        )

    else:

        performance = (
            data.sort_values(
                selected_period,
                ascending=True
            )
            .head(20)
            .copy()
        )

    performance_display = pd.DataFrame({

        "Ticker": performance["Ticker"],
        "Price": performance["Price"].map(format_price),
        f"{selected_period} Change": performance[selected_period].map(format_percent),
        "Volume": performance["Volume"].map(format_volume)

    })

    st.dataframe(
        performance_display,
        use_container_width=True,
        hide_index=True
    )


    # ==============================
    # 3. MARKET FORECAST
    # ==============================

    st.divider()

    st.markdown(
        '<div class="section-title">🔮 3. Market Forecast</div>',
        unsafe_allow_html=True
    )

    st.caption(
        "Top 20 tickers ranked by historical momentum and technical trend score."
    )

    forecast_data = (
        data[data["Forecast"] == "BULLISH"]
        .sort_values(
            "Forecast Score",
            ascending=False
        )
        .head(20)
        .copy()
    )

    if forecast_data.empty:

        st.warning(
            "No bullish opportunities were identified in this scan."
        )

    else:

        forecast_display = pd.DataFrame({

            "Ticker": forecast_data["Ticker"],
            "Price": forecast_data["Price"].map(format_price),
            "Forecast": forecast_data["Forecast"],
            "Confidence": forecast_data["Confidence"].map(
                lambda x: f"{x:.0f}%"
            ),
            "Forecast Score": forecast_data["Forecast Score"].map(
                lambda x: f"{x:.2f}"
            ),
            "Monthly Return": forecast_data["Monthly"].map(format_percent),
            "Yearly Return": forecast_data["Yearly"].map(format_percent),
            "RSI": forecast_data["RSI"].map(
                lambda x: f"{x:.2f}"
            )

        })

        st.dataframe(
            forecast_display,
            use_container_width=True,
            hide_index=True
        )

    st.caption(
        "Forecast is a model-based technical estimate, not a guaranteed prediction. "
        "Confidence represents the number of bullish conditions met."
    )


# ==============================
# INITIAL STATE
# ==============================

elif data is None:

    st.info(
        "Select a market and click **Run Market Analysis** "
        "to generate the three market monitoring tables."
    )


# ==============================
# FOOTER
# ==============================

st.divider()

st.caption(
    "Beunta Market AI | Trading Explorer | "
    "Market data powered by Yahoo Finance"
)
