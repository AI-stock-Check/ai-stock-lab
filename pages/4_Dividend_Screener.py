
import streamlit as st
import yfinance as yf
import pandas as pd


st.set_page_config(
    page_title="Dividend Screener | Beunta Market AI",
    page_icon="💰",
    layout="wide"
)


# ==============================
# YAHOO FINANCE DIVIDEND SCREENER
# ==============================

@st.cache_data(ttl=3600)
def get_dividend_candidates(region):

    query = yf.EquityQuery(
        "and",
        [
            yf.EquityQuery("eq", ["region", region]),
            yf.EquityQuery("gt", ["forward_dividend_yield", 0])
        ]
    )

    response = yf.screen(
        query,
        size=50,
        sortField="forward_dividend_yield",
        sortAsc=False
    )

    return response.get("quotes", [])


# ==============================
# GET DETAILED STOCK DATA
# ==============================

@st.cache_data(ttl=3600)
def get_stock_details(ticker):

    try:
        info = yf.Ticker(ticker).info or {}

        price = (
            info.get("currentPrice")
            or info.get("regularMarketPrice")
        )

        dividend_yield = info.get("dividendYield")

        annual_dividend = (
            info.get("dividendRate")
            or info.get("trailingAnnualDividendRate")
        )

        if dividend_yield is not None:
            dividend_yield = float(dividend_yield)

            if dividend_yield <= 1:
                dividend_yield *= 100

        if annual_dividend is None and price and dividend_yield:
            annual_dividend = price * dividend_yield / 100

        payout_ratio = info.get("payoutRatio")

        if payout_ratio is not None:
            payout_ratio = float(payout_ratio) * 100

        ex_date = info.get("exDividendDate")

        if ex_date:
            ex_date = pd.to_datetime(
                ex_date, unit="s"
            ).date()
        else:
            ex_date = "N/A"

        return {
            "Price": price,
            "Dividend Yield (%)": dividend_yield,
            "Annual Dividend": annual_dividend,
            "Payout Ratio (%)": payout_ratio,
            "5Y Avg Dividend Yield": info.get(
                "fiveYearAvgDividendYield"
            ),
            "Ex-Dividend Date": ex_date,
            "Currency": info.get("currency", "")
        }

    except Exception:
        return None


# ==============================
# USER INTERFACE
# ==============================

st.title("💰 Dividend Screener")
st.caption("US & Indonesia Dividend Stock Analysis")
st.divider()

market = st.radio(
    "Select Market",
    ["US Stocks", "Indonesia Stocks"],
    horizontal=True
)

st.info(
    "Yahoo Finance akan mencari saham pembagi dividen "
    "secara otomatis dan mengurutkannya berdasarkan Dividend Yield."
)

if st.button(
    "🔍 Analyze Dividend Stocks",
    type="primary",
    use_container_width=True
):

    region = "us" if market == "US Stocks" else "id"

    progress = st.progress(0)
    status = st.empty()

    try:
        candidates = get_dividend_candidates(region)

        if not candidates:
            st.warning(
                "Yahoo Finance tidak menemukan kandidat saham dividen."
            )
            st.stop()

        results = []

        total = len(candidates)

        for i, stock in enumerate(candidates):

            ticker = stock.get("symbol")

            if not ticker:
                continue

            status.write(
                f"Analyzing {ticker} ({i + 1}/{total})"
            )

            details = get_stock_details(ticker)

            if details and details.get("Dividend Yield (%)"):
                results.append({
                    "Ticker": ticker,
                    "Company": (
                        stock.get("longName")
                        or stock.get("shortName")
                        or ticker
                    ),
                    **details
                })

            progress.progress((i + 1) / total)

        status.success("Dividend screening completed.")

        if results:

            df = pd.DataFrame(results)

            df = df.sort_values(
                "Dividend Yield (%)",
                ascending=False
            ).head(50)

            df = df.reset_index(drop=True)
            df.insert(0, "Rank", range(1, len(df) + 1))

            st.subheader("🏆 Top 50 Dividend Stocks")

            col1, col2 = st.columns(2)

            col1.metric(
                "Dividend Stocks Found",
                len(df)
            )

            col2.metric(
                "Highest Dividend Yield",
                f"{df['Dividend Yield (%)'].max():.2f}%"
            )

            st.dataframe(
                df.style.format({
                    "Price": "{:,.2f}",
                    "Dividend Yield (%)": "{:.2f}%",
                    "Annual Dividend": "{:,.2f}",
                    "Payout Ratio (%)": "{:.2f}%"
                }, na_rep="N/A"),
                use_container_width=True,
                hide_index=True
            )

            st.download_button(
                "⬇️ Download CSV",
                df.to_csv(index=False).encode("utf-8"),
                file_name="beunta_top_50_dividend_stocks.csv",
                mime="text/csv"
            )

        else:
            st.warning(
                "Tidak ditemukan saham dengan data dividen valid."
            )

    except Exception as e:
        st.error(
            f"Gagal mengambil data Yahoo Finance: {e}"
        )
        st.caption(
            "Pastikan versi yfinance mendukung EquityQuery dan screen()."
        )

st.divider()

st.caption(
    "Data source: Yahoo Finance. Dividend yield bukan jaminan "
    "pembayaran dividen di masa depan. Dividen spesial dapat "
    "memengaruhi angka yield."
)
