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
            (df["ETF"] == "N") &
            (df["Test Issue"] == "N") &
            (df["Listing Exchange"].isin(["Q", "N", "A"]))
        ]

        df = df.dropna(subset=["Symbol"])
        df = df[~df["Symbol"].str.contains(r"[\$^]", na=False)]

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
            (columns[col] for col in possible_columns if col in columns),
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
# APP CONFIGURATION
# ==============================


st.set_page_config(
    page_title="Beunta Market AI",
    page_icon="📈",
    layout="wide"
)

# ==============================
# BEUNTA MARKET AI HEADER
# ==============================

st.markdown("""
<style>
.beunta-header {
    display: flex;
    justify-content: space-between;
    align-items: center;
    padding: 10px 5px 20px 5px;
    gap: 20px;
}

.beunta-title {
    font-size: 38px;
    font-weight: 800;
    color: var(--text-color);
    white-space: nowrap;
}

.eyes {
    display: inline-block;
    transform-origin: center;
    animation: blink 4s infinite;
}

@keyframes blink {
    0%, 45%, 48%, 100% { transform: scaleY(1); }
    46%, 47% { transform: scaleY(0.08); }
}

.beunta-subtitle {
    opacity: 0.65;
    font-size: 15px;
    margin-top: 5px;
}

.stock-chart {
    width: 150px;
    height: 90px;
    overflow: visible;
    flex-shrink: 0;
}

.stock-animation {
    transform-box: fill-box;
    transform-origin: center;
    animation: marketMove 3s ease-in-out infinite alternate;
}

.stock-line {
    fill: none;
    stroke: #16c784;
    stroke-width: 4;
    stroke-linecap: round;
    stroke-linejoin: round;
    stroke-dasharray: 300;
    stroke-dashoffset: 300;
    animation: drawLine 3s ease-in-out infinite alternate;
}

@keyframes marketMove {
    from { transform: translateY(7px); }
    to { transform: translateY(-7px); }
}

@keyframes drawLine {
    from { stroke-dashoffset: 300; }
    to { stroke-dashoffset: 0; }
}

@media (max-width: 600px) {
    .beunta-title {
        font-size: 25px;
        white-space: normal;
    }

    .stock-chart {
        width: 95px;
        height: 65px;
    }
}
</style>

<div class="beunta-header">
    <div>
        <div class="beunta-title">
            📈 Beunta Market AI <span class="eyes">👀</span>
        </div>

        <div class="beunta-subtitle">
            Intelligent Investment Analysis
        </div>
    </div>

    <svg class="stock-chart" viewBox="0 0 180 100">
        <defs>
            <linearGradient id="stockGradient" x1="0" y1="1" x2="0" y2="0">
                <stop offset="0%" stop-color="#16c784" stop-opacity="0.05"/>
                <stop offset="100%" stop-color="#16c784" stop-opacity="0.4"/>
            </linearGradient>
        </defs>

        <g class="stock-animation">
            <path
                d="M5 75 L30 60 L50 68 L75 35 L95 48 L120 20 L145 30 L175 5 L175 100 L5 100 Z"
                fill="url(#stockGradient)"
            />

            <polyline
                class="stock-line"
                points="5,75 30,60 50,68 75,35 95,48 120,20 145,30 175,5"
            />

            <circle cx="175" cy="5" r="5" fill="#16c784">
                <animate
                    attributeName="r"
                    values="4;7;4"
                    dur="1.5s"
                    repeatCount="indefinite"
                />
            </circle>
        </g>
    </svg>
</div>
""", unsafe_allow_html=True)

st.caption(
    "AI-Powered Stock & ETF Investment Analysis"
)

st.divider()


# ==============================
# LOAD STOCK DATABASE
# ==============================

us_stocks = load_us_stocks()
us_etfs = load_us_etfs()
indo_stocks = load_indonesia_stocks()

st.caption(f"Total saham US: {len(us_stocks):,}")
st.caption(f"Total saham Indonesia: {len(indo_stocks):,}")
st.caption(f"Total US ETF: {len(us_etfs):,}")

# ==============================
# MARKET SELECTION
# ==============================


market = st.selectbox(
    "Pilih Market",
    [
        "US Stocks",
        "US ETFs",
        "Indonesia - IHSG All Market"
    ]
)

# Pilih database sesuai market

if market == "US Stocks":
    available_tickers = us_stocks

elif market == "US ETFs":
    available_tickers = us_etfs

else:
    available_tickers = indo_stocks

st.caption(
    f"Total instrumen tersedia: {len(available_tickers):,}"
)


# ==============================
# ASSET INPUT
# ==============================


ticker_input = st.selectbox(
    "Cari atau pilih kode saham / ETF",
    options=[""] + available_tickers,
    index=0,
    placeholder="Ketik ticker, contoh NVDA, VOO, BBCA.JK"
)

ticker_input = ticker_input.upper().strip()


# ==============================
# ANALYSIS BUTTON
# ==============================


analyze_button = st.button(
    "🔍 Analyze Investment",
    type="primary",
    use_container_width=True,
    disabled=not ticker_input
)


st.divider()



if analyze_button:
    if ticker_input not in available_tickers:
        st.error("Ticker tidak ditemukan dalam database market ini.")

    else:
        st.session_state["selected_ticker"] = ticker_input
        st.session_state["selected_market"] = market

        st.switch_page("pages/2_Analysis.py")


st.caption(
    f"Market: {market} | "
    f"Updated: {datetime.now(ZoneInfo('America/New_York')).strftime('%Y-%m-%d %H:%M %Z')}"
)

