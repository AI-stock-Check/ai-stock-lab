import numpy as np
from scoring_engine import generate_analysis
import streamlit as st
import yfinance as yf
import pandas as pd
import plotly.graph_objects as go
from plotly.subplots import make_subplots
from datetime import timedelta
from streamlit_autorefresh import st_autorefresh

st.set_page_config(
   
    page_title="Supercuan Analysis",
    page_icon="📊",
    layout="wide"
)

# AUTO REFRESH EVERY 5 MINUTES

st_autorefresh(
    interval=300000,
    key="market_data_refresh"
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

if st.button("🔄 Refresh Data Sekarang"):
    st.cache_data.clear()
    st.rerun()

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

    ath_history = stock.history(
    period="max",
    interval="1d",
    auto_adjust=False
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

# ATH CALCULATION

if not ath_history.empty:
    ath_price = ath_history["High"].max()
else:
    ath_price = np.nan

distance_from_ath = (
    (latest_price / ath_price) - 1
) * 100 if pd.notna(ath_price) and ath_price > 0 else np.nan

# YTD RETURN

current_year = history.index[-1].year

year_history = stock.history(
    start=f"{current_year}-01-01",
    end=f"{current_year + 1}-01-01",
    interval="1d",
    auto_adjust=True
)

if not year_history.empty:
    year_start_price = year_history["Close"].iloc[0]

    ytd_return = (
        (latest_price / year_start_price) - 1
    ) * 100
else:
    ytd_return = np.nan

currency = "Rp" if market == "Indonesia - IHSG All Market" else "$"

col1, col2, col3 = st.columns(3)

col4, col5, col6 = st.columns(3)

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

col4.metric(
    "All-Time High (ATH)",
    f"{currency}{ath_price:,.2f}" if pd.notna(ath_price) else "N/A"
)

col5.metric(
    "Kondisi dari ATH",
    f"{distance_from_ath:+.2f}%" if pd.notna(distance_from_ath) else "N/A"
)

col6.metric(
    "YTD Return",
    f"{ytd_return:+.2f}%" if pd.notna(ytd_return) else "N/A"
)

st.caption(
    "Data terakhir: "
    + history.index[-1].strftime("%Y-%m-%d")
)

# SLOT RECOMMENDATION DI ATAS CHART
recommendation_section = st.container()

# CHART PERIOD

st.divider()
st.subheader("📈 Interactive Technical Chart")

period = st.radio(
    "Pilih Periode Grafik",
    ["1D", "1M", "3M", "6M", "1Y", "10Y"],
    index=4,
    horizontal=True
)

days = {
    "1M": 30,
    "3M": 90,
    "6M": 180,
    "1Y": 365
}
if period == "1D":
    chart_data = stock.history(
        period="1d",
        interval="5m",
        auto_adjust=True
    )

elif period == "1M":
    chart_data = stock.history(
        period="1mo",
        interval="1d",
        auto_adjust=True
    )

elif period == "3M":
    chart_data = stock.history(
        period="3mo",
        interval="1d",
        auto_adjust=True
    )

elif period == "6M":
    chart_data = stock.history(
        period="6mo",
        interval="1d",
        auto_adjust=True
    )

elif period == "1Y":
    chart_data = stock.history(
        period="1y",
        interval="1d",
        auto_adjust=True
    )

elif period == "10Y":
    chart_data = stock.history(
        period="10y",
        interval="1d",
        auto_adjust=True
    )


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

# FILTER CHART PERIOD

chart_history = chart_data.dropna(
    subset=["Close"]
).copy()

# CALCULATE CHART MOVING AVERAGES

chart_history["MA20"] = chart_history["Close"].rolling(20).mean()
chart_history["MA50"] = chart_history["Close"].rolling(50).mean()
chart_history["MA200"] = chart_history["Close"].rolling(200).mean()
# CALCULATE RSI

delta = chart_history["Close"].diff()
gain = delta.clip(lower=0)
loss = -delta.clip(upper=0)

avg_gain = gain.rolling(14).mean()
avg_loss = loss.rolling(14).mean()

rs = avg_gain / avg_loss.replace(0, np.nan)

chart_history["RSI"] = 100 - (100 / (1 + rs))

# CALCULATE MACD

ema12 = chart_history["Close"].ewm(span=12, adjust=False).mean()
ema26 = chart_history["Close"].ewm(span=26, adjust=False).mean()

chart_history["MACD"] = ema12 - ema26
chart_history["Signal"] = chart_history["MACD"].ewm(
    span=9,
    adjust=False
).mean()

# SGOV RAW PRICE DATA (WITHOUT DIVIDEND ADJUSTMENT)

if ticker.strip().upper() == "SGOV":

    raw_history = stock.history(
        period="1y",
        interval="1d",
        auto_adjust=False
    )

    if not raw_history.empty:

        raw_history = raw_history.dropna(subset=["Close"])

        chart_history = raw_history.loc[
            raw_history.index >= (
                raw_history.index[-1] - timedelta(days=days[period])
            )
        ].copy()

# INTERACTIVE PLOTLY CHART


# SPECIAL CHART FOR SGOV

if ticker.strip().upper() == "SGOV":

    fig = make_subplots(
        rows=2,
        cols=1,
        shared_xaxes=True,
        vertical_spacing=0.08,
        row_heights=[0.75, 0.25],
        subplot_titles=(
            "SGOV Price Movement",
            "Trading Volume"
        )
    )

    fig.add_trace(
        go.Scatter(
            x=chart_history.index,
            y=chart_history["Close"],
            mode="lines",
            name="SGOV Price",
            line=dict(width=2)
        ),
        row=1, col=1
    )

    fig.add_trace(
        go.Bar(
            x=chart_history.index,
            y=chart_history["Volume"],
            name="Volume"
        ),
        row=2, col=1
    )

    price_min = chart_history["Close"].min()
    price_max = chart_history["Close"].max()
    price_range = price_max - price_min
    padding = max(price_range * 0.20, 0.02)

    fig.update_yaxes(
        range=[price_min - padding, price_max + padding],
        row=1, col=1
    )

    fig.update_layout(
        height=650,
        hovermode="x unified",
        legend=dict(orientation="h", y=1.02, x=0),
        margin=dict(l=20, r=20, t=70, b=20)
    )

else:

    fig = make_subplots(
        rows=4,
        cols=1,
        shared_xaxes=True,
        vertical_spacing=0.04,
        row_heights=[0.48, 0.15, 0.18, 0.19],
        subplot_titles=(
            "Price & Moving Averages",
            "Trading Volume",
            "RSI (14)",
            "MACD"
        )
    )

    fig.add_trace(
        go.Candlestick(
            x=chart_history.index,
            open=chart_history["Open"],
            high=chart_history["High"],
            low=chart_history["Low"],
            close=chart_history["Close"],
            name="Price"
        ),
        row=1, col=1
    )

    for ma in ["MA20", "MA50", "MA200"]:
        fig.add_trace(
            go.Scatter(
                x=chart_history.index,
                y=chart_history[ma],
                mode="lines",
                name=ma
            ),
            row=1, col=1
        )

    fig.add_trace(
        go.Bar(
            x=chart_history.index,
            y=chart_history["Volume"],
            name="Volume"
        ),
        row=2, col=1
    )

    fig.add_trace(
        go.Scatter(
            x=chart_history.index,
            y=chart_history["RSI"],
            mode="lines",
            name="RSI"
        ),
        row=3, col=1
    )

    fig.add_hline(y=70, line_dash="dash", row=3, col=1)
    fig.add_hline(y=30, line_dash="dash", row=3, col=1)
    fig.update_yaxes(range=[0, 100], row=3, col=1)

    fig.add_trace(
        go.Bar(
            x=chart_history.index,
            y=chart_history["MACD"] - chart_history["Signal"],
            name="MACD Histogram"
        ),
        row=4, col=1
    )

    fig.add_trace(
        go.Scatter(
            x=chart_history.index,
            y=chart_history["MACD"],
            mode="lines",
            name="MACD"
        ),
        row=4, col=1
    )

    fig.add_trace(
        go.Scatter(
            x=chart_history.index,
            y=chart_history["Signal"],
            mode="lines",
            name="Signal"
        ),
        row=4, col=1
    )

    fig.update_layout(
        height=950,
        xaxis_rangeslider_visible=False,
        hovermode="x unified",
        legend=dict(orientation="h", y=1.02, x=0),
        margin=dict(l=20, r=20, t=70, b=20)
    )

st.plotly_chart(
    fig,
    use_container_width=True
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

if ticker.strip().upper() == "SGOV":

    st.info(
        "Cash Equivalent / Stable ETF — "
        "Technical BUY/SELL signal tidak diterapkan."
    )

    st.metric(
        "Investment Classification",
        "Cash Equivalent"
    )

else:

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

    # RISK CONFIRMATION

    is_overbought = (
        pd.notna(latest_rsi) and latest_rsi > 70
    )

    is_deep_drawdown = (
        pd.notna(distance_from_ath)
        and distance_from_ath <= -20
    )

    # FINAL SIGNAL

    if valid_signals < 5:
        st.warning("Data indikator belum cukup.")

    elif is_overbought and is_deep_drawdown:
        st.error(
            "HIGH RISK — Overbought + Deep Drawdown"
        )

    elif is_overbought:
        st.warning(
            "CAUTION — Bullish momentum, but Overbought"
        )

    elif is_deep_drawdown:
        st.warning(
            "CAUTION — More than 20% below ATH"
        )

    elif score >= 4:
        st.success("Strong Bullish")

    elif score >= 2:
        st.success("Bullish")

    elif score >= -1:
        st.info("Neutral")

    elif score >= -3:
        st.warning("Bearish")

    else:
        st.error("Strong Bearish")

    st.metric(
        "Technical Score",
        f"{score}/{valid_signals}"
    )

    # RISK INDICATORS

    col1, col2 = st.columns(2)

    col1.metric(
        "RSI Risk",
        "Overbought" if is_overbought else "Normal"
    )

    col2.metric(
        "ATH Risk",
        "Deep Drawdown" if is_deep_drawdown else "Normal"
    )


# FUNDAMENTAL & INVESTMENT RECOMMENDATION
recommendation_section.divider()
recommendation_section.markdown(
    "<h2 style='text-align: center;'>Fundamental & Investment Recommendation</h2>",
    unsafe_allow_html=True
)

info = {}
funds_data = None
fund_overview = None
fund_operations = None

try:
    info = stock.info
except Exception:
    st.warning("Data fundamental gagal diambil dari Yahoo Finance.")


# YAHOO FINANCE ANALYST RECOMMENDATION

st.divider()


recommendation_key = str(
    info.get("recommendationKey", "")
).lower().replace(" ", "_")

recommendation_labels = {
    "strong_buy": "Strong Buy",
    "buy": "Buy",
    "hold": "Hold",
    "sell": "Sell",
    "strong_sell": "Strong Sell"
}

yahoo_recommendation = recommendation_labels.get(
    recommendation_key,
    "N/A"
)

recommendation_mean = info.get("recommendationMean")
analyst_count = info.get("numberOfAnalystOpinions")



# SUPERCUAN AI RECOMMENDATION

st.divider()


# GENERATE SUPERCUAN RECOMMENDATION

if market == "US ETFs" and ticker.strip().upper() == "SGOV":
    supercuan_recommendation = "HOLD"
    recommendation_reason = "SGOV merupakan cash equivalent dengan volatilitas harga rendah."
    technical_score_display = "N/A"

elif market == "US ETFs":
    technical_score_display = f"{score}/{valid_signals}"

    if valid_signals < 5:
        supercuan_recommendation = "N/A"
        recommendation_reason = "Data teknikal belum cukup."

    elif is_overbought or is_deep_drawdown:
        supercuan_recommendation = "HOLD"
        recommendation_reason = "Momentum atau kondisi drawdown membutuhkan konfirmasi."

    elif score >= 2:
        supercuan_recommendation = "BUY"
        recommendation_reason = "Indikator teknikal ETF cenderung bullish."

    elif score >= -1:
        supercuan_recommendation = "HOLD"
        recommendation_reason = "Sinyal teknikal ETF belum menunjukkan arah kuat."

    else:
        supercuan_recommendation = "SELL"
        recommendation_reason = "Indikator teknikal ETF cenderung bearish."

elif ticker.strip().upper() == "SGOV":
    supercuan_recommendation = "HOLD"
    recommendation_reason = "SGOV dikategorikan sebagai cash equivalent."
    technical_score_display = "N/A"

else:
    technical_score_display = f"{score}/{valid_signals}"

    if valid_signals < 5:
        supercuan_recommendation = "N/A"
        recommendation_reason = "Data teknikal belum cukup."

    elif is_overbought and is_deep_drawdown:
        supercuan_recommendation = "HOLD"
        recommendation_reason = (
            "Momentum overbought dan harga jauh di bawah ATH. "
            "Risiko masih tinggi."
        )

    elif is_overbought:
        supercuan_recommendation = "HOLD"
        recommendation_reason = (
            "Harga sedang overbought. Tunggu konfirmasi sebelum membeli."
        )

    elif is_deep_drawdown:
        supercuan_recommendation = "HOLD"
        recommendation_reason = (
            "Harga jauh di bawah ATH. Perlu konfirmasi tren."
        )

    elif score >= 2:
        supercuan_recommendation = "BUY"
        recommendation_reason = (
            "Indikator teknikal cenderung bullish."
        )

    elif score >= -1:
        supercuan_recommendation = "HOLD"
        recommendation_reason = (
            "Sinyal teknikal belum menunjukkan arah yang kuat."
        )

    else:
        supercuan_recommendation = "SELL"
        recommendation_reason = (
            "Indikator teknikal cenderung bearish."
        )


# DISPLAY YAHOO AND SUPERCUAN SIDE BY SIDE

col_yahoo, col_supercuan = recommendation_section.columns(2)

with col_yahoo:
    st.markdown("### Yahoo Finance")

    if yahoo_recommendation in ["Buy", "Strong Buy"]:
        st.success(f"**{yahoo_recommendation}**")
    elif yahoo_recommendation == "Hold":
        st.warning(f"**{yahoo_recommendation}**")
    elif yahoo_recommendation in ["Sell", "Strong Sell"]:
        st.error(f"**{yahoo_recommendation}**")
    else:
        st.info("N/A")

    st.metric(
        "Number of Analysts",
        analyst_count if analyst_count is not None else "N/A"
    )

    if recommendation_mean is not None:
        st.caption(
            f"Recommendation Mean: {recommendation_mean:.2f} "
            "(1 = Strong Buy, 5 = Strong Sell)"
        )

with col_supercuan:
    st.markdown("### Supercuan AI")

    if supercuan_recommendation == "BUY":
        st.success("**BUY**")
    elif supercuan_recommendation == "HOLD":
        st.warning("**HOLD**")
    elif supercuan_recommendation == "SELL":
        st.error("**SELL**")
    else:
        st.info("**N/A**")

    st.metric("Technical Score", technical_score_display)

    st.caption("Analysis Reason:")
    st.write(recommendation_reason)

    if st.button("📊 Detail Analysis", key="detail_analysis_btn"):
        st.switch_page("pages/3_Detailed_Analysis.py")

# YAHOO VS SUPERCUAN COMPARISON

recommendation_section.divider()

col_left, col_center, col_right = recommendation_section.columns([1,2,1])

with col_center:
    st.markdown(
        "<h3 style='text-align: center;'>Yahoo vs Supercuan</h3>",
        unsafe_allow_html=True
    )

    yahoo_normalized = yahoo_recommendation.replace(
        "Strong ", ""
    ).upper()

    if yahoo_normalized == "N/A" or supercuan_recommendation == "N/A":
        st.info("Perbandingan rekomendasi belum tersedia.")
    elif yahoo_normalized == supercuan_recommendation:
        st.success("Kedua rekomendasi searah.")
    else:
        st.warning("Rekomendasi Yahoo dan Supercuan berbeda.")

   

if market == "US ETFs":
    try:
        funds_data = stock.funds_data
        fund_overview = funds_data.fund_overview
        fund_operations = funds_data.fund_operations
    except Exception:
        st.warning("Data khusus ETF gagal diambil dari Yahoo Finance.")


         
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
            percentage_value = value if abs(value) > 1 else value * 100
            display = f"{percentage_value:.2f}%"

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

    recommendation_section.dataframe(
        pd.DataFrame(rows),
        use_container_width=True,
        hide_index=True
    )


# ETF ANALYSIS

if market == "US ETFs":

    recommendation_section.subheader("ETF Analysis")

    def get_etf_value(key, fallback=None):
        for source in [fund_overview, fund_operations, info]:
            if isinstance(source, dict):
                value = source.get(key)
                if value is not None:
                    return value
        return fallback

   

    etf_data = {
        "ETF Name": info.get("longName", ticker),
        "Fund Family": get_etf_value("family"),
        "Category": get_etf_value("category"),
        "Legal Type": get_etf_value("legalType"),
        "Total Assets": get_etf_value("totalNetAssets", info.get("totalAssets")),

        "Expense Ratio": get_etf_value(
            "netExpenseRatio",
            info.get("netExpenseRatio")
         ),
        
        "Dividend Yield": get_etf_value("yield", info.get("yield")),
        "Beta": info.get("beta3Year"),
        "3-Year Average Return": info.get("threeYearAverageReturn"),
        "5-Year Average Return": info.get("fiveYearAverageReturn"),
    }

    percentage_fields = [
        "Expense Ratio",
        "Dividend Yield",
        "3-Year Average Return",
        "5-Year Average Return"
    ]

    rows = []

    for name, value in etf_data.items():

        if value is None:
            display = "N/A"

        elif name == "Total Assets":
            display = f"${value:,.0f}"

        elif name == "Expense Ratio":
            display = f"{value:.2f}%"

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

    recommendation_section.dataframe(
        pd.DataFrame(rows),
        use_container_width=True,
        hide_index=True
    )

st.caption(
    "Supercuan AI Stock Analyst | Market data provided by Yahoo Finance"
)
