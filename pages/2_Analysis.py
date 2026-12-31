import numpy as np
import streamlit as st
import yfinance as yf
import pandas as pd

st.title("📊 Investment Analysis")

if "selected_ticker" not in st.session_state:
    st.warning("Belum ada saham yang dipilih.")
    if st.button("← Kembali ke Home"):
        st.switch_page("app.py")
    st.stop()

ticker = st.session_state["selected_ticker"]
market = st.session_state["selected_market"]

st.subheader(f"Analisis {ticker}")
st.caption(f"Market: {market}")

if st.button("← Kembali ke Home"):
    st.switch_page("app.py")

with st.spinner(f"Mengambil data {ticker}..."):
    try:
        stock = yf.Ticker(ticker)

        history = stock.history(
            period="1y",
            interval="1d",
            auto_adjust=True
        )

        if history.empty:
            st.error("Data harga tidak tersedia.")
            st.stop()

        history = history.dropna(subset=["Close"])

        latest_price = history["Close"].iloc[-1]
        previous_price = history["Close"].iloc[-2]

        daily_change = (
            (latest_price - previous_price)
            / previous_price
        ) * 100

        latest_volume = history["Volume"].iloc[-1]

        currency = (
            "Rp"
            if market == "Indonesia - IHSG All Market"
            else "$"
        )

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

ema12 = history["Close"].ewm(span=12, adjust=False).mean()
ema26 = history["Close"].ewm(span=26, adjust=False).mean()

history["MACD"] = ema12 - ema26
history["Signal"] = history["MACD"].ewm(
    span=9,
    adjust=False
).mean()

st.line_chart(
    history[["Close", "MA20", "MA50", "MA200"]]
)

col1, col2 = st.columns(2)

col1.metric("RSI (14)", f"{history['RSI'].iloc[-1]:.2f}")
col2.metric("MACD", f"{history['MACD'].iloc[-1]:.2f}")

st.line_chart(history[["MACD", "Signal"]])

st.subheader("Technical Signal")

latest_rsi = history["RSI"].iloc[-1]
latest_price = history["Close"].iloc[-1]
latest_ma20 = history["MA20"].iloc[-1]
latest_ma50 = history["MA50"].iloc[-1]
latest_ma200 = history["MA200"].iloc[-1]
latest_macd = history["MACD"].iloc[-1]
latest_signal = history["Signal"].iloc[-1]

score = 0

if latest_rsi < 30:
    score += 1
elif latest_rsi > 70:
    score -= 1

if latest_price > latest_ma20:
    score += 1
else:
    score -= 1

if latest_price > latest_ma50:
    score += 1
else:
    score -= 1

if latest_price > latest_ma200:
    score += 1
else:
    score -= 1

if latest_macd > latest_signal:
    score += 1
else:
    score -= 1

if score >= 3:
    st.success("BUY - Technical trend bullish")
elif score <= -3:
    st.error("AVOID - Technical trend bearish")
else:
    st.warning("HOLD - Technical signal belum kuat")

st.divider()
st.subheader("Fundamental Analysis")

if market != "US ETFs":
    try:
        info = yf.Ticker(ticker).info

        fundamental_data = {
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

        for name, value in fundamental_data.items():
            if value is not None:
                if name in ["Revenue Growth", "Profit Margin", "ROE", "Dividend Yield"]:
                    fundamental_data[name] = f"{value * 100:.2f}%"
                elif name == "Market Cap":
                    fundamental_data[name] = f"{value:,.0f}"
                else:
                    fundamental_data[name] = f"{value:.2f}"

        st.dataframe(
            pd.DataFrame(
                fundamental_data.items(),
                columns=["Metric", "Value"]
            ),
            use_container_width=True,
            hide_index=True
        )

    except Exception as e:
        st.warning(f"Data fundamental tidak tersedia: {e}")
else:
    st.info("Analisis fundamental ETF akan menggunakan metrik khusus ETF pada tahap berikutnya.")

        st.metric("Technical Score", f"{score}/5")

        st.caption(
            "Data terakhir: "
            + history.index[-1].strftime("%Y-%m-%d")
        )

    except Exception as e:
        st.error(f"Gagal mengambil data: {e}")

    except Exception as e:
        st.error(f"Gagal mengambil data: {e}")

