
import streamlit as st
import yfinance as yf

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

        st.subheader("Price History - 1 Year")
        st.line_chart(history["Close"])

        st.caption(
            "Data terakhir: "
            + history.index[-1].strftime("%Y-%m-%d")
        )

    except Exception as e:
        st.error(f"Gagal mengambil data: {e}")

