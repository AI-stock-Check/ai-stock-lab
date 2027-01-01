
import streamlit as st
import yfinance as yf
import pandas as pd
import numpy as np
import requests

from io import StringIO


# =========================================================
# 1. PAGE CONFIGURATION
# =========================================================

st.set_page_config(
    page_title="Trading Explorer - Beunta Market AI",
    page_icon="⚡",
    layout="wide"
)

st.markdown("""
<style>
.block-container {
    padding-top: 1.5rem;
    padding-bottom: 2rem;
}
.main-header {
    text-align: center;
    padding: 10px 0 18px;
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
    margin: 8px 0;
}
</style>
""", unsafe_allow_html=True)


# =========================================================
# 2. HEADER
# =========================================================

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


# =========================================================
# 3. MARKET DATABASE
# =========================================================

@st.cache_data(ttl=86400, show_spinner=False)
def load_us_stocks():

    url = "https://www.nasdaqtrader.com/dynamic/SymDir/nasdaqtraded.txt"

    try:
        response = requests.get(url, timeout=30)
        response.raise_for_status()

        df = pd.read_csv(
            StringIO(response.text),
            sep="|"
        )

        df = df[
            (df["ETF"] == "N") &
            (df["Test Issue"] == "N") &
            (df["Listing Exchange"].isin(["Q", "N", "A"]))
        ]

        df = df.dropna(subset=["Symbol"])

        df = df[
            ~df["Symbol"].astype(str).str.contains(
                r"[\$^]", na=False
            )
        ]

        return sorted(
            df["Symbol"].astype(str).str.strip().unique().tolist()
        )

    except Exception as e:
        st.error(f"Failed to load US Stocks database: {e}")
        return []


@st.cache_data(ttl=86400, show_spinner=False)
def load_us_etfs():

    url = "https://www.nasdaqtrader.com/dynamic/SymDir/nasdaqtraded.txt"

    try:
        response = requests.get(url, timeout=30)
        response.raise_for_status()

        df = pd.read_csv(
            StringIO(response.text),
            sep="|"
        )

        df = df[
            (df["ETF"] == "Y") &
            (df["Test Issue"] == "N") &
            (df["Listing Exchange"].isin(["Q", "N", "A"]))
        ]

        df = df.dropna(subset=["Symbol"])

        df = df[
            ~df["Symbol"].astype(str).str.contains(
                r"[\$^]", na=False
            )
        ]

        return sorted(
            df["Symbol"].astype(str).str.strip().unique().tolist()
        )

    except Exception as e:
        st.error(f"Failed to load US ETFs database: {e}")
        return []


@st.cache_data(ttl=86400, show_spinner=False)
def load_indonesia_stocks():

    url = (
        "https://raw.githubusercontent.com/"
        "wildangunawan/Dataset-Saham-IDX/master/"
        "List%20Emiten/all.csv"
    )

    try:
        response = requests.get(url, timeout=30)
        response.raise_for_status()

        df = pd.read_csv(StringIO(response.text))

        possible_columns = [
            "kode",
            "symbol",
            "ticker",
            "code",
            "kode saham",
            "kode_emiten"
        ]

        columns = {
            str(col).strip().lower(): col
            for col in df.columns
        }

        ticker_column = next(
            (
                columns[col]
                for col in possible_columns
                if col in columns
            ),
            df.columns[0]
        )

        tickers = (
            df[ticker_column]
            .dropna()
            .astype(str)
            .str.strip()
            .str.upper()
        )

        tickers = tickers[
            tickers.str.match(r"^[A-Z0-9]+$")
        ]

        return sorted(set(tickers + ".JK"))

    except Exception as e:
        st.error(f"Failed to load Indonesia Stocks database: {e}")
        return []


with st.spinner("Loading market databases..."):

    us_stocks = load_us_stocks()
    us_etfs = load_us_etfs()
    indo_stocks = load_indonesia_stocks()


# =========================================================
# 4. MARKET SELECTION
# =========================================================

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

    available_tickers = us_stocks
    currency_symbol = "$"

elif market == "US ETFs":

    available_tickers = us_etfs
    currency_symbol = "$"

else:

    available_tickers = indo_stocks
    currency_symbol = "Rp"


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


# =========================================================
# 5. FORMAT FUNCTIONS
# =========================================================

def format_price(value):

    if value is None or pd.isna(value):
        return "N/A"

    return f"{currency_symbol}{value:,.2f}"


def format_volume(value):

    if value is None or pd.isna(value):
        return "N/A"

    return f"{value:,.0f}"


def format_money(value):

    if value is None or pd.isna(value):
        return "N/A"

    return f"{currency_symbol}{value:,.0f}"


def format_percent(value):

    if value is None or pd.isna(value):
        return "N/A"

    return f"{value:+.2f}%"


# =========================================================
# 6. MARKET DATA ENGINE
# =========================================================

@st.cache_data(ttl=3600, show_spinner=False)
def download_market_data_v3(tickers):

    results = []
    batch_size = 50

    tickers = list(tickers)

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

            for symbol in batch:

                try:

                    if isinstance(raw.columns, pd.MultiIndex):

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

                    else:

                        if len(batch) != 1:
                            continue

                        df = raw.copy()

                    if not {"Close", "Volume"}.issubset(df.columns):
                        continue

                    df = df[
                        ["Close", "Volume"]
                    ].dropna()

                    if len(df) < 22:
                        continue

                    close = df["Close"].astype(float)
                    volume = df["Volume"].astype(float)

                    price = float(close.iloc[-1])

                    if not np.isfinite(price) or price <= 0:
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

                    # PERIOD RETURNS

                    def period_return(days):

                        if len(close) <= days:
                            return np.nan

                        previous = float(
                            close.iloc[-days - 1]
                        )

                        if previous <= 0:
                            return np.nan

                        return (
                            price / previous - 1
                        ) * 100

                    daily = period_return(1)
                    weekly = period_return(5)
                    monthly = period_return(21)
                    ret_3m = period_return(63)
                    ret_6m = period_return(126)
                    yearly = period_return(252)

                    # MOVING AVERAGES

                    ma20 = float(close.tail(20).mean())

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

                    if avg_loss.iloc[-1] == 0:

                        if avg_gain.iloc[-1] > 0:
                            rsi = 100.0
                        else:
                            rsi = 50.0

                    else:

                        rs = (
                            avg_gain.iloc[-1] /
                            avg_loss.iloc[-1]
                        )

                        rsi = 100 - (100 / (1 + rs))

                    if not np.isfinite(rsi):
                        rsi = 50.0

                    # MOMENTUM FALLBACK

                    if pd.isna(monthly):
                        continue

                    if pd.isna(ret_3m):
                        ret_3m = monthly

                    if pd.isna(ret_6m):
                        ret_6m = ret_3m

                    # BEUNTA FORECAST SCORE

                    forecast_score = (
                        monthly * 0.40
                        + ret_3m * 0.35
                        + ret_6m * 0.25
                    )

                    if price > ma20:
                        forecast_score += 5

                    if not np.isnan(ma50) and ma20 > ma50:
                        forecast_score += 5

                    if not np.isnan(ma200) and price > ma200:
                        forecast_score += 5

                    if 45 <= rsi <= 70:
                        forecast_score += 5

                    # MOMENTUM PROJECTION

                    daily_momentum = (
                        np.log1p(monthly / 100) / 21 * 0.40
                        + np.log1p(ret_3m / 100) / 63 * 0.35
                        + np.log1p(ret_6m / 100) / 126 * 0.25
                    )

                    forecast_1m = (
                        np.exp(daily_momentum * 21) - 1
                    ) * 100

                    forecast_3m = (
                        np.exp(daily_momentum * 63) - 1
                    ) * 100

                    forecast_6m = (
                        np.exp(daily_momentum * 126) - 1
                    ) * 100

                    # MARKET DIRECTION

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

                    results.append({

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
                        "MA200": ma200,

                        "Forecast": forecast,
                        "Forecast Score": forecast_score,
                        "Confidence": confidence,

                        "Forecast 1M": forecast_1m,
                        "Forecast 3M": forecast_3m,
                        "Forecast 6M": forecast_6m
                    })

                except Exception:
                    continue

        except Exception:
            continue

    return pd.DataFrame(results)


# =========================================================
# 7. YAHOO FINANCE ANALYST DATA
# =========================================================

@st.cache_data(ttl=21600, show_spinner=False)
def get_analyst_benchmark(symbol, current_price):

    result = {
        "Covered": False,
        "Recommendation": "NO COVERAGE",
        "Analyst Count": 0,
        "Strong Buy": 0,
        "Buy": 0,
        "Hold": 0,
        "Sell": 0,
        "Strong Sell": 0,
        "Target Price": None,
        "Target Upside": None,
        "Target High": None,
        "Target Low": None,
        "Median Target": None,
        "Bullish": False
    }

    try:

        ticker = yf.Ticker(symbol)

        # -----------------------------------------
        # 1. ANALYST PRICE TARGETS
        # -----------------------------------------

        try:

            targets = ticker.get_analyst_price_targets()

            if isinstance(targets, dict):

                result["Target Price"] = targets.get("mean")
                result["Target High"] = targets.get("high")
                result["Target Low"] = targets.get("low")
                result["Median Target"] = targets.get("median")

        except Exception:
            pass

        # -----------------------------------------
        # 2. RECOMMENDATION SUMMARY
        # -----------------------------------------

        try:

            recommendations = ticker.get_recommendations_summary()

            if (
                recommendations is not None
                and not recommendations.empty
            ):

                current_row = recommendations.iloc[0]

                if "period" in recommendations.columns:

                    current_period = recommendations[
                        recommendations["period"] == "0m"
                    ]

                    if not current_period.empty:
                        current_row = current_period.iloc[0]

                for key in [
                    "strongBuy",
                    "buy",
                    "hold",
                    "sell",
                    "strongSell"
                ]:

                    value = current_row.get(key, 0)

                    if pd.isna(value):
                        value = 0

                    result[
                        {
                            "strongBuy": "Strong Buy",
                            "buy": "Buy",
                            "hold": "Hold",
                            "sell": "Sell",
                            "strongSell": "Strong Sell"
                        }[key]
                    ] = int(value)

                result["Analyst Count"] = sum([
                    result["Strong Buy"],
                    result["Buy"],
                    result["Hold"],
                    result["Sell"],
                    result["Strong Sell"]
                ])

        except Exception:
            pass

        # -----------------------------------------
        # 3. YAHOO INFO
        # -----------------------------------------

        try:

            info = ticker.info

            yahoo_recommendation = info.get(
                "recommendationKey"
            )

            yahoo_analyst_count = info.get(
                "numberOfAnalystOpinions"
            )

            if yahoo_analyst_count is not None:

                result["Analyst Count"] = max(
                    result["Analyst Count"],
                    int(yahoo_analyst_count)
                )

            if yahoo_recommendation:

                result["Recommendation"] = str(
                    yahoo_recommendation
                ).replace("_", " ").upper()

            if result["Target Price"] is None:

                result["Target Price"] = info.get(
                    "targetMeanPrice"
                )

            if result["Target High"] is None:

                result["Target High"] = info.get(
                    "targetHighPrice"
                )

            if result["Target Low"] is None:

                result["Target Low"] = info.get(
                    "targetLowPrice"
                )

        except Exception:
            pass

        # -----------------------------------------
        # 4. VALIDATE DATA
        # -----------------------------------------

        target = result["Target Price"]

        if (
            target is not None
            and current_price > 0
            and result["Analyst Count"] > 0
        ):

            target = float(target)

            if np.isfinite(target) and target > 0:

                result["Target Price"] = target

                result["Target Upside"] = (
                    (target / current_price) - 1
                ) * 100

                result["Covered"] = True

        # -----------------------------------------
        # 5. DETERMINE YAHOO ANALYST BULLISH VIEW
        # -----------------------------------------

        recommendation = result["Recommendation"]

        bullish_recommendations = [
            "STRONG BUY",
            "BUY"
        ]

        if recommendation in bullish_recommendations:

            result["Bullish"] = (
                result["Covered"]
                and result["Target Upside"] > 0
            )

        elif recommendation == "NO COVERAGE":

            positive_votes = (
                result["Strong Buy"] + result["Buy"]
            )

            negative_votes = (
                result["Hold"]
                + result["Sell"]
                + result["Strong Sell"]
            )

            result["Bullish"] = (
                result["Covered"]
                and positive_votes > negative_votes
                and result["Target Upside"] > 0
            )

        return result

    except Exception:
        return result


# =========================================================
# 8. MARKET SCANNER
# =========================================================

st.markdown(
    '<div class="section-title">🔍 Market Scanner</div>',
    unsafe_allow_html=True
)

st.caption(
    f"Selected market: {market} | "
    f"Available instruments: {len(available_tickers):,}"
)

if not available_tickers:

    st.warning(
        "No tickers found in the selected market database. "
        "Please refresh the page and try again."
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

            market_data = download_market_data_v3(
                tuple(available_tickers)
            )

            if market_data.empty:

                st.error(
                    "Unable to retrieve market data. "
                    "Please try again later."
                )

            else:

                st.session_state["trading_market_data"] = market_data
                st.session_state["trading_market_scanned"] = market

                st.success(
                    f"Successfully analyzed "
                    f"{len(market_data):,} tickers."
                )


# =========================================================
# 9. LOAD SCAN RESULTS
# =========================================================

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

    # =====================================================
    # 10. LIQUIDITY MONITOR
    # =====================================================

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

        "Avg Dollar Volume 20D": liquidity[
            "Avg Dollar Volume 20D"
        ].map(format_money)

    })

    st.dataframe(
        liquidity_display,
        use_container_width=True,
        hide_index=True
    )

    # =====================================================
    # 11. PERFORMANCE MONITOR
    # =====================================================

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

    valid_performance = data.dropna(
        subset=[selected_period]
    )

    if performance_type == "Top Gainers":

        performance = (
            valid_performance.sort_values(
                selected_period,
                ascending=False
            )
            .head(20)
            .copy()
        )

    else:

        performance = (
            valid_performance.sort_values(
                selected_period,
                ascending=True
            )
            .head(20)
            .copy()
        )

    performance_display = pd.DataFrame({

        "Ticker": performance["Ticker"],

        "Price": performance["Price"].map(format_price),

        f"{selected_period} Change": performance[
            selected_period
        ].map(format_percent),

        "Volume": performance["Volume"].map(format_volume)

    })

    st.dataframe(
        performance_display,
        use_container_width=True,
        hide_index=True
    )

    # =====================================================
    # 12. MARKET FORECAST
    # =====================================================

    st.divider()

    st.markdown(
        '<div class="section-title">🔮 3. Market Forecast</div>',
        unsafe_allow_html=True
    )

    st.caption(
        "Independent comparison between Yahoo Finance analyst "
        "consensus and the Beunta internal momentum model."
    )

    # =====================================================
    # 12A. YAHOO FINANCE / WALL STREET ANALYST
    # =====================================================

    st.subheader(
        "🌎 Yahoo Finance / Wall Street Bullish Forecast"
    )

    st.caption(
        "Only actual Yahoo Finance analyst recommendations "
        "and analyst price targets are used."
    )

    yahoo_candidates = (
        data.sort_values(
            "Avg Dollar Volume 20D",
            ascending=False
        )
        .head(100)
        .copy()
    )

    st.info(
        f"Checking Yahoo analyst coverage for "
        f"{len(yahoo_candidates)} liquid tickers."
    )
    
    analyst_rows = []
    covered_count = 0

    progress = st.progress(0)

    for i, (_, row) in enumerate(yahoo_candidates.iterrows()):

        analyst = get_analyst_benchmark(
            row["Ticker"],
            float(row["Price"])
        )

        if analyst["Covered"]:
            covered_count += 1

        if analyst["Bullish"]:

            analyst_rows.append({

                "Ticker": row["Ticker"],

                "Wall Street View": analyst["Recommendation"],

                "Analysts": analyst["Analyst Count"],

                "Current Price": format_price(
                    row["Price"]
                ),

                "Average Target": format_price(
                    analyst["Target Price"]
                ),

                "Target Upside": format_percent(
                    analyst["Target Upside"]
                ),

                "High Target": format_price(
                    analyst["Target High"]
                    if analyst["Target High"] is not None
                    else np.nan
                ),

                "Low Target": format_price(
                    analyst["Target Low"]
                    if analyst["Target Low"] is not None
                    else np.nan
                ),

                # Internal data for filtering and sorting
                "_strong_buy": analyst["Strong Buy"],
                "_buy": analyst["Buy"],
                "_upside_sort": analyst["Target Upside"]

            })

        progress.progress(
            (i + 1) / len(yahoo_candidates)
        )

    progress.empty()

    # =====================================================
    # BUY + STRONG BUY FILTER
    # =====================================================

    if analyst_rows:

        yahoo_df = pd.DataFrame(analyst_rows)

        st.markdown("**Filter Bullish Analyst Votes**")

        analyst_filter = st.selectbox(
            "Minimum combined BUY + STRONG BUY votes",
            options=[
                "All Coverage",
                "At least 3 votes",
                "At least 5 votes",
                "At least 10 votes",
                "At least 15 votes",
                "At least 20 votes"
            ],
            index=2,
            key="yahoo_analyst_filter"
        )

        minimum_buy_votes = {
            "All Coverage": 0,
            "At least 3 votes": 3,
            "At least 5 votes": 5,
            "At least 10 votes": 10,
            "At least 15 votes": 15,
            "At least 20 votes": 20
        }[analyst_filter]

        # Filter using actual Yahoo recommendation counts
        filtered_df = yahoo_df[
            (
                yahoo_df["_strong_buy"] +
                yahoo_df["_buy"]
            ) >= minimum_buy_votes
        ].copy()

        # Sort by analyst target upside
        filtered_df = filtered_df.sort_values(
            "_upside_sort",
            ascending=False
        ).head(20)

        # Remove internal calculation columns
        filtered_df = filtered_df.drop(
            columns=[
                "_strong_buy",
                "_buy",
                "_upside_sort"
            ]
        )

        st.success(
            f"Found {len(filtered_df)} matching stocks | "
            f"Analyst-covered tickers checked: {covered_count}"
        )

        if filtered_df.empty:

            st.warning(
                "No stocks match the selected BUY + STRONG BUY vote threshold."
            )

        else:

            # -----------------------------------------
            # WALL STREET VIEW COLORS
            # -----------------------------------------

            def color_wallstreet(value):

                if value == "STRONG BUY":

                    return (
                        "background-color: #198754;"
                        "color: white;"
                        "font-weight: bold;"
                        "text-align: center;"
                    )

                elif value == "BUY":

                    return (
                        "background-color: #d1e7dd;"
                        "color: #146c43;"
                        "font-weight: bold;"
                        "text-align: center;"
                    )

                return "text-align: center;"

            styled_table = (
                filtered_df.style
                .map(
                    color_wallstreet,
                    subset=["Wall Street View"]
                )
                .set_properties(
                    subset=["Wall Street View", "Analysts"],
                    **{
                        "text-align": "center",
                        "vertical-align": "middle"
                    }
                )
            )

            st.dataframe(
                styled_table,
                use_container_width=True,
                hide_index=True
            )

    else:

        st.warning(
            f"No Yahoo analyst-backed bullish candidates found. "
            f"Analyst-covered tickers found: {covered_count}. "
            "No analyst predictions have been fabricated."
        )

    st.caption(
        "Source: Yahoo Finance analyst data. "
        "Bullish classification requires a Buy/Strong Buy recommendation "
        "and positive analyst target upside. "
        "Filter is based on the actual Strong Buy + Buy recommendation counts."
    )

    
    # =====================================================
    # 12B. BEUNTA AI MODEL
    # =====================================================

    st.divider()

    st.subheader(
        "🤖 Beunta AI Prediction Model"
    )

    st.caption(
        "Internal projections based on historical momentum "
        "and technical indicators."
    )

    forecast_data = (
        data[
            data["Forecast"] == "BULLISH"
        ]
        .sort_values(
            "Forecast Score",
            ascending=False
        )
        .head(20)
        .copy()
    )

    if forecast_data.empty:

        st.warning(
            "No bullish opportunities were identified "
            "by the Beunta model."
        )

    else:

        model_display = pd.DataFrame({

            "Ticker": forecast_data["Ticker"],

            "Direction": forecast_data["Forecast"],

            "Current Price": forecast_data["Price"].map(format_price),

            "1M Estimated Return": forecast_data[
                "Forecast 1M"
            ].map(format_percent),

            "3M Estimated Return": forecast_data[
                "Forecast 3M"
            ].map(format_percent),

            "6M Estimated Return": forecast_data[
                "Forecast 6M"
            ].map(format_percent),

            "Model Score": forecast_data[
                "Forecast Score"
            ].map(lambda x: f"{x:.2f}"),

            "Confidence": forecast_data[
                "Confidence"
            ].map(lambda x: f"{x:.0f}%"),

            "RSI": forecast_data["RSI"].map(
                lambda x: f"{x:.2f}"
            )

        })

        st.dataframe(
            model_display,
            use_container_width=True,
            hide_index=True
        )

    st.caption(
        "Important: Beunta projections are historical momentum "
        "extrapolations, not guaranteed future returns. "
        "Confidence is a technical-condition score, "
        "not a statistically calibrated probability."
    )


elif data is None:

    st.info(
        "Select a market and click Run Market Analysis "
        "to generate the three market monitoring tables."
    )


elif scanned_market != market:

    st.info(
        f"You selected {market}. "
        "Click Run Market Analysis to scan this market."
    )


# =========================================================
# 13. FOOTER
# =========================================================

st.divider()

st.caption(
    "Beunta Market AI | Trading Explorer | "
    "Market data powered by Yahoo Finance"
)
