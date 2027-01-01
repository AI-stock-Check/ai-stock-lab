
import streamlit as st
import yfinance as yf
import numpy as np
import pandas as pd

from scoring_engine import (
    generate_analysis,
    ETF_WEIGHTS,
    STOCK_WEIGHTS
)


# =========================================================
# 1. PAGE CONFIGURATION
# =========================================================

st.set_page_config(
    page_title="Supercuan Detailed Analysis",
    page_icon="📊",
    layout="wide"
)

st.title("📊 Supercuan AI Detailed Analysis")


# =========================================================
# 2. CHECK SELECTED TICKER
# =========================================================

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
# 3. GENERAL DISPLAY FUNCTIONS
# =========================================================

def show_component_details(component_name, score, details):

    st.subheader(component_name)

    col1, col2 = st.columns(2)

    with col1:

        st.metric(
            "Final Component Score",
            f"{score:.2f}/100" if score is not None else "N/A"
        )

    with col2:

        if score is not None:

            if score >= 85:
                st.success("Very Strong")

            elif score >= 70:
                st.success("Strong")

            elif score >= 45:
                st.info("Moderate")

            elif score >= 30:
                st.warning("Weak")

            else:
                st.error("Very Weak")

    if details:

        df = pd.DataFrame(details)

        st.dataframe(
            df,
            use_container_width=True,
            hide_index=True
        )

    else:

        st.info("Factor data is not available.")

    st.divider()


def show_scoring_breakdown(scores, weights):

    available_weight = sum(
        weights.get(name, 0)
        for name, score in scores.items()
        if score is not None
    )

    rows = []

    for name, score in scores.items():

        weight = weights.get(name, 0)

        contribution = (
            score * weight / available_weight
            if score is not None and available_weight > 0
            else None
        )

        rows.append({
            "Component": name,
            "Score": round(score, 2) if score is not None else "N/A",
            "Weight": f"{weight}%",
            "Weighted Contribution": (
                round(contribution, 2)
                if contribution is not None else "N/A"
            )
        })

    st.dataframe(
        rows,
        use_container_width=True,
        hide_index=True
    )

    st.caption(
        "Komponen tanpa data tidak dihitung. "
        "Bobot komponen tersedia dinormalisasi."
    )


def format_number(value, suffix=""):

    try:

        if value is None or not np.isfinite(float(value)):
            return "N/A"

        return f"{float(value):,.2f}{suffix}"

    except (TypeError, ValueError):
        return "N/A"


# =========================================================
# 4. GET YAHOO FINANCE DATA
# =========================================================

try:

    stock = yf.Ticker(ticker)

    info = stock.info

    if not isinstance(info, dict):
        info = {}

    history = stock.history(
        period="1y",
        interval="1d"
    )

    if history is None:
        history = pd.DataFrame()

except Exception as e:

    st.warning(f"Gagal mengambil data Yahoo Finance: {e}")

    info = {}
    history = pd.DataFrame()
    stock = None


# =========================================================
# 5. INVESTMENT DATA
# =========================================================

st.divider()
st.header("Investment Data")

col1, col2, col3 = st.columns(3)

with col1:

    st.metric(
        "Ticker",
        ticker
    )

with col2:

    st.metric(
        "Market",
        market
    )

with col3:

    st.metric(
        "Company / ETF",
        info.get("longName", ticker)
    )

current_price = info.get(
    "currentPrice",
    info.get("regularMarketPrice")
)

st.metric(
    "Current Market Price",
    format_number(current_price)
)


# =========================================================
# 6. PREPARE ETF DATA
# =========================================================

etf_scoring_data = {}

if is_etf:

    etf_scoring_data = {

        "expenseRatio": info.get("netExpenseRatio"),

        "totalAssets": info.get("totalAssets"),

        "threeYearReturn": info.get("threeYearAverageReturn"),

        "fiveYearReturn": info.get("fiveYearAverageReturn"),

        "beta": info.get("beta3Year")
    }


# =========================================================
# 7. RUN SCORING ENGINE
# =========================================================

analysis_result = generate_analysis(
    ticker=ticker,
    market=market,
    info=info,
    history=history,
    etf_data=etf_scoring_data if is_etf else None
)

scores = analysis_result.get("scores", {})

details = analysis_result.get("details", {})

st.write(
    details.get("Personal Market Strategy", [])
)

overall = analysis_result.get("overall_score")

recommendation = analysis_result.get("recommendation", "HOLD")

confidence = analysis_result.get("confidence", "Low")

reason = analysis_result.get("reason", "")


# =========================================================
# 8. OVERALL AI RECOMMENDATION
# =========================================================

st.divider()
st.header("Supercuan AI Recommendation")

col1, col2, col3 = st.columns(3)

with col1:

    st.metric(
        "Overall Score",
        f"{overall:.2f}/100" if overall is not None else "N/A"
    )

with col2:

    st.metric(
        "Recommendation",
        recommendation
    )

with col3:

    st.metric(
        "Confidence",
        confidence
    )

st.info(reason)


# =========================================================
# 9. OVERALL SCORING BREAKDOWN
# =========================================================

st.header("Overall Scoring Breakdown")

if is_etf:

    show_scoring_breakdown(
        scores,
        ETF_WEIGHTS
    )

else:

    show_scoring_breakdown(
        scores,
        STOCK_WEIGHTS
    )


# =========================================================
# 10. ETF DETAILED ANALYSIS
# =========================================================

if is_etf:

    st.divider()
    st.header("ETF Factor Analysis")

    show_component_details(
        "1. ETF Quality",
        scores.get("ETF Quality"),
        details.get("ETF Quality", [])
    )

    show_component_details(
        "2. ETF Valuation",
        scores.get("ETF Valuation"),
        details.get("ETF Valuation", [])
    )

    show_component_details(
        "3. ETF Performance",
        scores.get("ETF Performance"),
        details.get("ETF Performance", [])
    )

    show_component_details(
        "4. Personal Market Strategy",
        scores.get("Personal Market Strategy"),
        details.get("Personal Market Strategy", [])
    )

    # -----------------------------------------------------
    # ETF ADDITIONAL INFORMATION
    # -----------------------------------------------------

    st.header("ETF Additional Information")

    expense = info.get("netExpenseRatio")
    aum = info.get("totalAssets")
    three_year = info.get("threeYearAverageReturn")
    five_year = info.get("fiveYearAverageReturn")
    beta = info.get("beta3Year")
    dividend_yield = info.get("yield")
    ath = info.get("allTimeHigh")

    etf_metrics = [

        {
            "Metric": "Expense Ratio",
            "Value": format_number(expense, "%")
        },

        {
            "Metric": "Assets Under Management",
            "Value": f"${aum:,.0f}" if aum is not None else "N/A"
        },

        {
            "Metric": "3-Year Average Return",
            "Value": format_number(
                three_year * 100 if three_year is not None else None,
                "%"
            )
        },

        {
            "Metric": "5-Year Average Return",
            "Value": format_number(
                five_year * 100 if five_year is not None else None,
                "%"
            )
        },

        {
            "Metric": "3-Year Beta",
            "Value": format_number(beta)
        },

        {
            "Metric": "Dividend Yield",
            "Value": format_number(
                dividend_yield * 100
                if dividend_yield is not None else None,
                "%"
            )
        },

        {
            "Metric": "All-Time High",
            "Value": format_number(ath)
        }
    ]

    st.dataframe(
        etf_metrics,
        use_container_width=True,
        hide_index=True
    )

    st.caption(
        "Dividend Yield ditampilkan sebagai informasi tambahan "
        "dan tidak masuk ke dalam ETF scoring."
    )


# =========================================================
# 11. STOCK DETAILED ANALYSIS
# =========================================================

else:

    st.divider()
    st.header("Stock Factor Analysis")

    # -----------------------------------------------------
    # FUNDAMENTAL
    # -----------------------------------------------------

    show_component_details(
        "1. Fundamental Analysis",
        scores.get("Fundamental"),
        details.get("Fundamental", [])
    )

    # -----------------------------------------------------
    # VALUATION
    # -----------------------------------------------------

    show_component_details(
        "2. Valuation Analysis",
        scores.get("Valuation"),
        details.get("Valuation", [])
    )

    # -----------------------------------------------------
    # TECHNICAL
    # -----------------------------------------------------

    show_component_details(
        "3. Technical Analysis",
        scores.get("Technical"),
        details.get("Technical", [])
    )

    # -----------------------------------------------------
    # ANALYST SENTIMENT
    # -----------------------------------------------------

    show_component_details(
        "4. Analyst Sentiment",
        scores.get("Analyst Sentiment"),
        details.get("Analyst Sentiment", [])
    )

    # -----------------------------------------------------
    # RISK ASSESSMENT
    # -----------------------------------------------------

    st.header("5. Risk Assessment")

    risk_score = scores.get("Risk Assessment")

    risk_details = details.get("Risk Assessment", [])

    if risk_score is not None:

        st.metric(
            "Risk Assessment Score",
            f"{risk_score:.2f}/100"
        )

        if risk_score >= 75:

            st.success(
                "Low Risk - Risk profile is relatively stable."
            )

        elif risk_score >= 50:

            st.info(
                "Moderate Risk - Risk remains manageable."
            )

        else:

            st.warning(
                "High Risk - Risk profile requires caution."
            )

    if risk_details:

        st.subheader("Risk Factor Breakdown")

        st.dataframe(
            pd.DataFrame(risk_details),
            use_container_width=True,
            hide_index=True
        )

    else:

        st.info("Risk factor data is not available.")

    st.divider()

    # -----------------------------------------------------
    # ADDITIONAL ANALYST INFORMATION
    # -----------------------------------------------------

    st.header("Additional Analyst Information")

    analyst_count = info.get("numberOfAnalystOpinions")

    recommendation_key = info.get(
        "recommendationKey",
        "N/A"
    )

    recommendation_mean = info.get("recommendationMean")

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
            format_number(recommendation_mean)
        )


# =========================================================
# 12. ADDITIONAL TECHNICAL INDICATORS
# =========================================================

st.divider()
st.header("Additional Technical Indicators")

if not history.empty:

    try:

        close = history["Close"]

        if isinstance(close, pd.DataFrame):
            close = close.iloc[:, 0]

        close = pd.to_numeric(
            close,
            errors="coerce"
        ).dropna()

        if len(close) >= 30:

            ma20 = close.rolling(20).mean().iloc[-1]

            ma50 = close.rolling(50).mean().iloc[-1]

            ma200 = (
                close.rolling(200).mean().iloc[-1]
                if len(close) >= 200 else np.nan
            )

            delta = close.diff()

            gain = delta.clip(lower=0).rolling(14).mean()

            loss = -delta.clip(upper=0).rolling(14).mean()

            rs = gain / loss.replace(0, np.nan)

            rsi = (
                100 - (100 / (1 + rs))
            ).iloc[-1]

            ema12 = close.ewm(
                span=12,
                adjust=False
            ).mean()

            ema26 = close.ewm(
                span=26,
                adjust=False
            ).mean()

            macd = ema12 - ema26

            signal = macd.ewm(
                span=9,
                adjust=False
            ).mean()

            technical_metrics = [

                {
                    "Indicator": "Current Price",
                    "Value": format_number(close.iloc[-1])
                },

                {
                    "Indicator": "MA20",
                    "Value": format_number(ma20)
                },

                {
                    "Indicator": "MA50",
                    "Value": format_number(ma50)
                },

                {
                    "Indicator": "MA200",
                    "Value": format_number(ma200)
                },

                {
                    "Indicator": "RSI (14)",
                    "Value": format_number(rsi)
                },

                {
                    "Indicator": "MACD",
                    "Value": format_number(macd.iloc[-1])
                },

                {
                    "Indicator": "MACD Signal",
                    "Value": format_number(signal.iloc[-1])
                }
            ]

            st.dataframe(
                technical_metrics,
                use_container_width=True,
                hide_index=True
            )

        else:

            st.warning(
                "Data historis belum cukup untuk indikator teknikal."
            )

    except Exception as e:

        st.warning(
            f"Gagal menghitung indikator teknikal: {e}"
        )

else:

    st.warning("Data teknikal tidak tersedia.")


# =========================================================
# 13. BACK BUTTON
# =========================================================

st.divider()

if st.button("⬅ Kembali ke Analysis"):

    st.switch_page("pages/2_Analysis.py")
