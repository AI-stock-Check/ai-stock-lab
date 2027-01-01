
import streamlit as st
import yfinance as yf
import pandas as pd
import numpy as np
import requests
import matplotlib.pyplot as plt
import concurrent.futures

from datetime import datetime, timezone
from sklearn.model_selection import TimeSeriesSplit
from sklearn.metrics import accuracy_score
from lightgbm import LGBMClassifier
from io import StringIO
from zoneinfo import ZoneInfo


# ==============================
# APP CONFIGURATION
# ==============================

st.set_page_config(
    page_title="Beunta Market AI",
    page_icon="📈",
    layout="wide"
)


# ==============================
# STOCK DATABASE
# ==============================

@st.cache_data(ttl=86400)
def load_us_stocks():

    url = "https://www.nasdaqtrader.com/dynamic/SymDir/nasdaqtraded.txt"

    try:
        response = requests.get(url, timeout=30)
        response.raise_for_status()

        df = pd.read_csv(StringIO(response.text), sep="|")

        df = df[
            (df["ETF"].astype(str).str.strip() == "N") &
            (df["Test Issue"].astype(str).str.strip() == "N") &
            (df["Listing Exchange"].astype(str).str.strip().isin(["Q", "N", "A"]))
        ]

        df = df.dropna(subset=["Symbol"])

        return sorted(df["Symbol"].astype(str).unique().tolist())

    except Exception as e:
        st.error(f"Gagal mengambil database saham US: {e}")
        return []


@st.cache_data(ttl=86400)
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
            "kode", "symbol", "ticker",
            "code", "kode saham", "kode_emiten"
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

        return sorted(set((tickers + ".JK").tolist()))

    except Exception as e:
        st.error(f"Gagal mengambil database saham Indonesia: {e}")
        return []


@st.cache_data(ttl=86400)
def load_us_etfs():

    url = "https://www.nasdaqtrader.com/dynamic/SymDir/nasdaqtraded.txt"

    try:
        response = requests.get(url, timeout=30)
        response.raise_for_status()

        df = pd.read_csv(StringIO(response.text), sep="|")

        df = df[
            (df["ETF"].astype(str).str.strip() == "Y") &
            (df["Test Issue"].astype(str).str.strip() == "N")
        ]

        df = df.dropna(subset=["Symbol"])

        tickers = (
            df["Symbol"]
            .astype(str)
            .str.strip()
            .str.upper()
        )

        tickers = tickers[
            tickers.str.match(r"^[A-Z0-9.-]+$")
        ]

        return sorted(tickers.unique().tolist())

    except Exception as e:
        st.error(f"Gagal mengambil database US ETF: {e}")
        return []


# ==============================
# PRICE HISTORY
# ==============================

@st.cache_data(ttl=900)
def load_price_history(ticker):

    try:
        stock = yf.Ticker(ticker)

        history = stock.history(
            period="1y",
            interval="1d",
            auto_adjust=True
        )

        if history.empty:
            return None

        history = history.dropna(subset=["Close"])

        if history.empty:
            return None

        return history

    except Exception:
        return None


# ==============================
# HEADER STYLE
# ==============================

st.markdown("""
<style>

.block-container {
    padding-top: 1rem !important;
}

.beunta-header {
    text-align: center;
    padding: 10px 10px 8px;
    font-family: sans-serif;
}

.beunta-title {
    font-size: 38px;
    font-weight: 800;
    letter-spacing: -1.5px;
    line-height: 1.2;
    margin-bottom: 4px;
}

.beunta-subtitle {
    font-size: 17px;
    font-weight: 600;
    margin-bottom: 3px;
}

.beunta-description {
    font-size: 12px;
    font-weight: 400;
    opacity: 0.7;
}

.eyes {
    display: inline-block;
    animation: blink 4s infinite;
}

.chart-line {
    display: inline-block;
    animation: marketMove 2s ease-in-out infinite alternate;
}

@keyframes blink {
    0%, 45%, 48%, 100% { transform: scaleY(1); }
    46%, 47% { transform: scaleY(0.08); }
}

@keyframes marketMove {
    from { transform: translateY(5px); }
    to { transform: translateY(-5px); }
}

@media (max-width: 768px) {
    .beunta-title { font-size: 29px; }
    .beunta-subtitle { font-size: 15px; }
    .beunta-description { font-size: 11px; }
}

</style>

<div class="beunta-header">
    <div class="beunta-title">
        <span class="chart-line">📈</span>
        Beunta Market AI
        <span class="eyes">👀</span>
    </div>
    <div class="beunta-subtitle">
        Intelligent Investment Analysis
    </div>
    <div class="beunta-description">
        AI-Powered Stock & ETF Investment Analysis
    </div>
</div>
""", unsafe_allow_html=True)


# ==============================
# LOAD STOCK DATABASE
# ==============================

us_stocks = load_us_stocks()
us_etfs = load_us_etfs()
indo_stocks = load_indonesia_stocks()


# ==============================
# SHARE DATABASE WITH TRADING EXPLORER
# ==============================

st.session_state["us_stocks_database"] = us_stocks
st.session_state["us_etfs_database"] = us_etfs
st.session_state["indo_stocks_database"] = indo_stocks




# ==============================
# DATABASE INFORMATION
# ==============================

st.divider()

col1, col2, col3 = st.columns(3)

with col1:
    st.markdown(f"""
    <div style="
        background-image:
            linear-gradient(rgba(0,0,0,0.35), rgba(0,0,0,0.45)),
            url('https://flagcdn.com/w640/us.png');
        background-size: cover;
        background-position: center;
        border-radius: 12px;
        padding: 25px 15px;
        text-align: center;
        border: 1px solid rgba(255,255,255,0.2);
    ">
        <div style="
            font-size: 15px;
            font-weight: 700;
            color: white;
            text-shadow: 1px 1px 4px black;
        ">Total Saham US</div>

        <div style="
            display: inline-block;
            font-size: 32px;
            font-weight: 900;
            color: #ffffff;
            margin-top: 10px;
            padding: 5px 16px;
            border-radius: 8px;
            background: rgba(0,0,0,0.75);
            text-shadow: 1px 2px 4px #000000;
            border: 1px solid rgba(255,255,255,0.45);
        ">{len(us_stocks):,}</div>
    </div>
    """, unsafe_allow_html=True)


with col2:
    st.markdown(f"""
    <div style="
        background-image:
            linear-gradient(rgba(0,0,0,0.35), rgba(0,0,0,0.45)),
            url('https://flagcdn.com/w640/id.png');
        background-size: cover;
        background-position: center;
        border-radius: 12px;
        padding: 25px 15px;
        text-align: center;
        border: 1px solid rgba(255,255,255,0.2);
    ">
        <div style="
            font-size: 15px;
            font-weight: 700;
            color: white;
            text-shadow: 1px 1px 4px black;
        ">Total Saham Indonesia</div>

        <div style="
            display: inline-block;
            font-size: 32px;
            font-weight: 900;
            color: #ffffff;
            margin-top: 10px;
            padding: 5px 16px;
            border-radius: 8px;
            background: rgba(0,0,0,0.75);
            text-shadow: 1px 2px 4px #000000;
            border: 1px solid rgba(255,255,255,0.45);
        ">{len(indo_stocks):,}</div>
    </div>
    """, unsafe_allow_html=True)


with col3:
    st.markdown(f"""
    <div style="
        background-image:
            linear-gradient(rgba(0,0,0,0.35), rgba(0,0,0,0.45)),
            url('https://flagcdn.com/w640/us.png');
        background-size: cover;
        background-position: center;
        border-radius: 12px;
        padding: 25px 15px;
        text-align: center;
        border: 1px solid rgba(255,255,255,0.2);
    ">
        <div style="
            font-size: 15px;
            font-weight: 700;
            color: white;
            text-shadow: 1px 1px 4px black;
        ">Total US ETF</div>

        <div style="
            display: inline-block;
            font-size: 32px;
            font-weight: 900;
            color: #ffffff;
            margin-top: 10px;
            padding: 5px 16px;
            border-radius: 8px;
            background: rgba(0,0,0,0.75);
            text-shadow: 1px 2px 4px #000000;
            border: 1px solid rgba(255,255,255,0.45);
        ">{len(us_etfs):,}</div>
    </div>
    """, unsafe_allow_html=True)


# ==============================
# SPACING BEFORE MARKET SELECTION
# ==============================

st.markdown(
    "<div style='height: 55px;'></div>",
    unsafe_allow_html=True
)


# ==============================
# MARKET, TICKER & ANALYZE - ONE ROW
# ==============================

col_market, col_ticker, col_analyze = st.columns([1, 2, 1])

with col_market:

    market = st.selectbox(
        "Pilih Market",
        [
            "US Stocks",
            "US ETFs",
            "Indonesia - IHSG All Market"
        ],
        key="main_market_select"
    )


if market == "US Stocks":
    available_tickers = us_stocks

elif market == "US ETFs":
    available_tickers = us_etfs

else:
    available_tickers = indo_stocks


with col_ticker:

    ticker_input = st.selectbox(
        "Cari atau pilih kode saham / ETF",
        options=[""] + available_tickers,
        index=0,
        placeholder="Ketik ticker, contoh NVDA, VOO, BBCA.JK",
        key="main_ticker_select"
    )

ticker_input = ticker_input.upper().strip()


with col_analyze:

    st.markdown(
        "<div style='height: 28px;'></div>",
        unsafe_allow_html=True
    )

    analyze_button = st.button(
        "🔍 Analyze Investment",
        type="primary",
        use_container_width=True,
        disabled=not ticker_input,
        key="main_analyze_button"
    )


st.caption(
    f"Total instrumen tersedia: {len(available_tickers):,}"
)


# ==============================
# RUN ANALYSIS
# ==============================

if analyze_button:

    if ticker_input not in available_tickers:

        st.error("Ticker tidak ditemukan dalam database market ini.")

    else:

        st.session_state["selected_ticker"] = ticker_input
        st.session_state["selected_market"] = market

        st.switch_page("pages/2_Analysis.py")


# ==============================
# EXPLORER NAVIGATION BUTTONS
# ==============================

col_btn1, col_btn2, col_btn3 = st.columns(3)

with col_btn1:

    if st.button(
        "📊 Open Stock Explorer",
        use_container_width=True,
        key="main_stock_explorer_button"
    ):
        st.session_state["show_stock_explorer"] = True


with col_btn2:

    if st.button(
        "💰 Open Dividend Screener",
        use_container_width=True,
        key="main_dividend_button"
    ):
        st.switch_page("pages/4_Dividend_Screener.py")


with col_btn3:

    if st.button(
        "⚡ Open Trading Explorer",
        use_container_width=True,
        key="main_trading_button"
    ):
        st.switch_page("pages/5_Trading_Explorer.py")


# ==============================
# FOOTER
# ==============================

st.divider()

st.caption(
    f"Market: {market} | "
    f"Updated: {datetime.now(ZoneInfo('America/New_York')).strftime('%Y-%m-%d %H:%M %Z')}"
)
