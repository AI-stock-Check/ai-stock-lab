
import streamlit as st
import yfinance as yf
import pandas as pd
import numpy as np

from yfinance import EquityQuery, FundQuery
from datetime import date, timedelta


st.set_page_config(
    page_title="Dividend Screener | Beunta Market AI",
    page_icon="💰",
    layout="wide"
)


# ==========================================
# CONFIGURATION
# ==========================================

MAX_CANDIDATES = 50
MAX_RESULTS = 50
CACHE_TTL = 3600


# ==========================================
# GET CANDIDATES FROM YAHOO FINANCE
# ==========================================

@st.cache_data(ttl=CACHE_TTL)
def get_dividend_candidates(market):

    try:

        # ==================================
        # US STOCKS
        # ==================================

        if market == "US Stocks":

            query = EquityQuery(
                "and",
                [
                    EquityQuery(
                        "eq",
                        ["region", "us"]
                    ),
                    EquityQuery(
                        "gt",
                        ["dividendYield", 0]
                    )
                ]
            )

            response = yf.screen(
                query,
                size=MAX_CANDIDATES,
                sortField="dividendYield",
                sortAsc=False
            )

        # ==================================
        # US ETFs
        # ==================================

        elif market == "US ETFs":

            query = FundQuery(
                "eq",
                ["region", "us"]
            )

            response = yf.screen(
                query,
                size=MAX_CANDIDATES,
                sortField="totalAssets",
                sortAsc=False
            )

        # ==================================
        # INDONESIA STOCKS
        # ==================================

        elif market == "Indonesia Stocks":

            query = EquityQuery(
                "and",
                [
                    EquityQuery(
                        "eq",
                        ["region", "id"]
                    ),
                    EquityQuery(
                        "gt",
                        ["dividendYield", 0]
                    )
                ]
            )

            response = yf.screen(
                query,
                size=MAX_CANDIDATES,
                sortField="dividendYield",
                sortAsc=False
            )

        else:
            return []

        candidates = response.get("quotes", [])

        if not candidates:
            return []

        # Remove duplicate tickers
        unique_candidates = []
        seen = set()

        for item in candidates:

            ticker = item.get("symbol")

            if not ticker:
                continue

            ticker = str(ticker).strip().upper()

            if ticker in seen:
                continue

            seen.add(ticker)

            item["symbol"] = ticker

            unique_candidates.append(item)

        return unique_candidates[:MAX_CANDIDATES]

    except Exception as e:

        raise Exception(
            f"Candidate search failed: {str(e)}"
        )


# ==========================================
# GET STOCK / ETF DIVIDEND DETAILS
# ==========================================

@st.cache_data(ttl=CACHE_TTL)
def get_stock_details(ticker):

    try:

        stock = yf.Ticker(ticker)

        # ==================================
        # HISTORICAL DATA
        # ==================================

        history = stock.history(
            period="3y",
            auto_adjust=False,
            actions=True
        )

        if history.empty:
            return None

        history = history.dropna(
            subset=["Close"]
        ).copy()

        if history.empty:
            return None

        # Normalize date index
        history.index = pd.to_datetime(
            history.index
        )

        if history.index.tz is not None:
            history.index = history.index.tz_localize(
                None
            )

        history = history.sort_index()

        today = date.today()
        current_year = today.year

        # ==================================
        # CURRENT PRICE
        # ==================================

        price = float(
            history["Close"].iloc[-1]
        )

        if (
            not np.isfinite(price)
            or price <= 0
        ):
            return None

        # ==================================
        # YTD PRICE PERFORMANCE
        # ==================================

        current_year_data = history[
            history.index.year == current_year
        ]

        previous_year_data = history[
            history.index.year < current_year
        ]

        ytd_return = None

        if (
            not current_year_data.empty
            and not previous_year_data.empty
        ):

            current_close = float(
                current_year_data["Close"].iloc[-1]
            )

            previous_close = float(
                previous_year_data["Close"].iloc[-1]
            )

            if (
                np.isfinite(current_close)
                and np.isfinite(previous_close)
                and previous_close > 0
            ):

                ytd_return = (
                    current_close / previous_close - 1
                ) * 100

        # ==================================
        # TTM DIVIDEND - LAST 365 DAYS
        # ==================================

        if "Dividends" not in history.columns:
            return None

        cutoff = today - timedelta(days=365)

        history_dates = history.index.date

        ttm_mask = [
            cutoff <= d <= today
            for d in history_dates
        ]

        ttm_history = history.loc[ttm_mask]

        ttm_dividends = (
            ttm_history["Dividends"].fillna(0)
        )

        ttm_dividend = float(
            ttm_dividends.sum()
        )

        if (
            not np.isfinite(ttm_dividend)
            or ttm_dividend <= 0
        ):
            return None

        ttm_yield = (
            ttm_dividend / price
        ) * 100

        # ==================================
        # DIVIDEND PAYMENT REGULARITY
        # ==================================

        all_dividends = (
            history["Dividends"].fillna(0)
        )

        all_dividends = all_dividends[
            all_dividends > 0
        ]

        ttm_payments = ttm_dividends[
            ttm_dividends > 0
        ]

        payment_count = len(ttm_payments)

        dividend_type = "Unknown"

        if payment_count >= 2:

            median_payment = float(
                all_dividends.median()
            )

            largest_payment = float(
                ttm_payments.max()
            )

            largest_share = (
                largest_payment / ttm_dividend
            )

            if (
                median_payment > 0
                and largest_payment >= median_payment * 3
                and largest_share >= 0.35
            ):

                dividend_type = (
                    "Possible Special / Irregular"
                )

            else:
                dividend_type = "Regular-looking"

        elif payment_count == 1:

            dividend_type = (
                "Single Payment / Review"
            )

        # ==================================
        # YAHOO FINANCE INFORMATION
        # ==================================

        try:
            info = stock.info or {}

        except Exception:
            info = {}

        # ==================================
        # FORWARD / INDICATED DIVIDEND
        # ==================================

        forward_dividend = (
            info.get("dividendRate")
            or info.get("forwardDividendPerShare")
        )

        try:

            if forward_dividend is not None:

                forward_dividend = float(
                    forward_dividend
                )

                if (
                    not np.isfinite(forward_dividend)
                    or forward_dividend <= 0
                ):
                    forward_dividend = None

        except (ValueError, TypeError):
            forward_dividend = None

        forward_yield = None

        if forward_dividend is not None:

            forward_yield = (
                forward_dividend / price
            ) * 100

        # ==================================
        # PAYOUT RATIO
        # ==================================

        payout_ratio = info.get("payoutRatio")

        try:

            if payout_ratio is not None:

                payout_ratio = float(
                    payout_ratio
                )

                if (
                    not np.isfinite(payout_ratio)
                    or payout_ratio < 0
                ):
                    payout_ratio = None

                else:
                    payout_ratio *= 100

        except (ValueError, TypeError):
            payout_ratio = None

        # ==================================
        # EX-DIVIDEND DATE
        # ==================================

        ex_date = info.get("exDividendDate")

        if ex_date:

            try:

                ex_date = pd.to_datetime(
                    ex_date,
                    unit="s"
                ).date()

            except Exception:
                ex_date = None

        # ==================================
        # DATA QUALITY WARNINGS
        # ==================================

        warnings = []

        if ttm_yield > 20:
            warnings.append("High TTM Yield")

        if (
            forward_yield is not None
            and forward_yield > 20
        ):
            warnings.append("High Indicated Yield")

        if dividend_type != "Regular-looking":
            warnings.append("Check Dividend Pattern")

        if (
            payout_ratio is not None
            and payout_ratio > 100
        ):
            warnings.append("Payout Above 100%")

        if forward_dividend is None:
            warnings.append("Forward Data Unavailable")

        warning_text = (
            " | ".join(warnings)
            if warnings
            else "No Flag"
        )

        # ==================================
        # RETURN DATA
        # ==================================

        return {
            "Price": price,
            "YTD Return (%)": ytd_return,
            "TTM Dividend": ttm_dividend,
            "TTM Yield (%)": ttm_yield,
            "Forward Dividend": forward_dividend,
            "Forward Yield (%)": forward_yield,
            "Payment Count": payment_count,
            "Dividend Type": dividend_type,
            "Payout Ratio (%)": payout_ratio,
            "Ex-Dividend Date": ex_date,
            "Currency": info.get("currency", ""),
            "Data Warning": warning_text
        }

    except Exception:
        return None


# ==========================================
# USER INTERFACE
# ==========================================

st.title("💰 Dividend Screener")

st.caption(
    "Dividend Analysis | TTM Yield | "
    "Forward / Indicated Yield | YTD Performance"
)

st.divider()

market = st.radio(
    "Select Market",
    [
        "US Stocks",
        "US ETFs",
        "Indonesia Stocks"
    ],
    horizontal=True
)

st.info(
    "Maksimal 50 kandidat per pencarian. "
    "TTM dihitung dari dividen aktual 365 hari terakhir. "
    "Forward Yield menggunakan annual dividend estimate "
    "dari Yahoo Finance."
)


# ==========================================
# RUN ANALYSIS
# ==========================================

if st.button(
    "🔍 Analyze Dividend",
    type="primary",
    use_container_width=True
):

    progress = st.progress(0)
    status = st.empty()

    try:

        candidates = get_dividend_candidates(market)

        if not candidates:

            st.warning(
                "Yahoo Finance tidak menemukan kandidat."
            )

            st.stop()

        results = []

        total = len(candidates)

        for i, stock_data in enumerate(candidates):

            ticker = stock_data.get("symbol")

            if not ticker:
                continue

            ticker = ticker.strip().upper()

            # Normalize Indonesia ticker
            if market == "Indonesia Stocks":

                if not ticker.endswith(".JK"):
                    ticker += ".JK"

            # Exclude preferred shares
            if market == "US Stocks":

                if "-P" in ticker:
                    continue

            status.write(
                f"Analyzing {ticker} ({i + 1}/{total})"
            )

            details = get_stock_details(ticker)

            if details is not None:

                results.append({
                    "Ticker": ticker,
                    "Company": (
                        stock_data.get("longName")
                        or stock_data.get("shortName")
                        or ticker
                    ),
                    **details
                })

            progress.progress(
                (i + 1) / total
            )

        status.success("Analysis completed.")

        # ==================================
        # DISPLAY RESULTS
        # ==================================

        if results:

            df = pd.DataFrame(results)

            df = df.sort_values(
                "TTM Yield (%)",
                ascending=False
            ).head(MAX_RESULTS)

            df = df.reset_index(drop=True)

            df.insert(
                0,
                "Rank",
                range(1, len(df) + 1)
            )

            st.subheader("🏆 Top Dividend Results")

            col1, col2, col3 = st.columns(3)

            col1.metric(
                "Instruments Found",
                len(df)
            )

            col2.metric(
                "Highest TTM Yield",
                f"{df['TTM Yield (%)'].max():.2f}%"
            )

            forward_values = df[
                "Forward Yield (%)"
            ].dropna()

            if not forward_values.empty:

                col3.metric(
                    "Highest Forward Yield",
                    f"{forward_values.max():.2f}%"
                )

            else:

                col3.metric(
                    "Highest Forward Yield",
                    "N/A"
                )

            st.caption(
                "Ranking berdasarkan TTM Yield tertinggi. "
                "Special / Irregular adalah indikasi otomatis "
                "berdasarkan pola pembayaran, bukan konfirmasi resmi."
            )

            # ==================================
            # DIVIDEND TYPE SUMMARY
            # ==================================

            st.subheader("Dividend Pattern Summary")

            type_counts = (
                df["Dividend Type"].value_counts()
            )

            summary_cols = st.columns(3)

            summary_labels = [
                "Regular-looking",
                "Possible Special / Irregular",
                "Single Payment / Review"
            ]

            for i, label in enumerate(summary_labels):

                summary_cols[i].metric(
                    label,
                    int(type_counts.get(label, 0))
                )

            # ==================================
            # RESULT TABLE
            # ==================================

            st.subheader("📊 Dividend Ranking")

            st.dataframe(
                df.style.format(
                    {
                        "Price": "{:,.2f}",
                        "YTD Return (%)": "{:+.2f}%",
                        "TTM Dividend": "{:,.4f}",
                        "TTM Yield (%)": "{:.2f}%",
                        "Forward Dividend": "{:,.4f}",
                        "Forward Yield (%)": "{:.2f}%",
                        "Payout Ratio (%)": "{:.2f}%"
                    },
                    na_rep="N/A"
                ),
                use_container_width=True,
                hide_index=True
            )

            # ==================================
            # DOWNLOAD CSV
            # ==================================

            st.download_button(
                "⬇️ Download CSV",
                df.to_csv(
                    index=False
                ).encode("utf-8"),
                file_name="beunta_dividend_screener.csv",
                mime="text/csv",
                use_container_width=True
            )

        else:

            st.warning(
                "Tidak ditemukan data dividen TTM yang valid."
            )

    except Exception as e:

        st.error(
            f"Gagal mengambil data Yahoo Finance: {e}"
        )

        st.caption(
            "Periksa koneksi Yahoo Finance dan versi yfinance."
        )


# ==========================================
# DISCLAIMER
# ==========================================

st.divider()

st.caption(
    "Data source: Yahoo Finance. "
    "TTM Yield adalah dividen aktual 365 hari terakhir "
    "dibagi harga terakhir. "
    "Forward Yield adalah indikasi annual dividend Yahoo Finance, "
    "bukan jaminan pembayaran dividen mendatang. "
    "Pola pembayaran hanya alat screening dan perlu diverifikasi."
)
