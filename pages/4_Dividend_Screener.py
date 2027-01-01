
import streamlit as st
import yfinance as yf
import pandas as pd
import numpy as np


from datetime import timedelta


# ==========================================
# PAGE CONFIGURATION
# ==========================================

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
# HELPER: SAFE NUMBER
# ==========================================

def safe_float(value):

    try:
        if value is None:
            return None

        result = float(value)

        if not np.isfinite(result):
            return None

        return result

    except (ValueError, TypeError):
        return None


# ==========================================
# GET CANDIDATES FROM YAHOO FINANCE
# ==========================================



# ==========================================
# GET DIVIDEND CANDIDATES
# NO CUSTOM EQUITYQUERY / FUNDQUERY
# ==========================================

@st.cache_data(ttl=CACHE_TTL)
def get_dividend_candidates(market):

    # ======================================
    # CURATED US HIGH DIVIDEND STOCKS
    # ======================================

    high_dividend_stocks = [
        "MO", "VZ", "T", "XOM", "CVX",
        "O", "EPD", "ENB", "BTI", "PM",
        "PFE", "BMY", "ABBV", "JNJ", "MRK",
        "KO", "PEP", "KHC", "GIS", "KMB",
        "UPS", "MMM", "IBM", "BEN", "TROW",
        "PRU", "MET", "USB", "KEY", "CFG",
        "WBA", "F", "VICI", "WPC", "SPG",
        "MAIN", "ARCC", "OBDC", "BXSL", "HTGC",
        "DOW", "LYB", "D", "DUK", "SO",
        "AEP", "BCE", "NLY", "AGNC", "EPR"
    ]

    # ======================================
    # CURATED US ETF UNIVERSE
    # ======================================

    us_etfs = [
        "SCHD", "VYM", "DVY", "HDV", "SPYD",
        "DGRO", "VIG", "JEPI", "JEPQ", "DIVO",
        "SPY", "VOO", "IVV", "SPLG", "SPYM",
        "QQQ", "QQQM", "DIA", "IWM", "VTI",
        "VXUS", "VNQ", "VNQI", "SGOV", "BIL",
        "SHV", "SHY", "IEF", "TLT", "LQD",
        "HYG", "JNK", "USFR", "TFLO", "BND",
        "AGG", "TIP", "VCSH", "VCIT", "VCLT",
        "SPHY", "USHY", "PFF", "PGX", "SDY",
        "NOBL", "FDVV", "SPHD", "QYLD"
    ]

    # ======================================
    # CURATED INDONESIA STOCKS
    # ======================================

    indonesia_stocks = [
        "BBCA.JK", "BBRI.JK", "BMRI.JK", "BBNI.JK",
        "BRIS.JK", "ARTO.JK", "BTPS.JK", "BNGA.JK",
        "BDMN.JK", "MEGA.JK", "BTPN.JK", "NISP.JK",
        "TLKM.JK", "ISAT.JK", "EXCL.JK", "TOWR.JK",
        "MTEL.JK", "TBIG.JK", "ASII.JK", "UNTR.JK",
        "AUTO.JK", "INDF.JK", "ICBP.JK", "MYOR.JK",
        "KLBF.JK", "SIDO.JK", "GGRM.JK", "HMSP.JK",
        "UNVR.JK", "AMRT.JK", "ACES.JK", "MAPI.JK",
        "ANTM.JK", "INCO.JK", "MDKA.JK", "PTBA.JK",
        "ITMG.JK", "AADI.JK", "ADMR.JK", "HRUM.JK",
        "MEDC.JK", "PGAS.JK", "AKRA.JK", "CTRA.JK",
        "BSDE.JK", "SMGR.JK", "INTP.JK", "JSMR.JK",
        "SMRA.JK", "PWON.JK"
    ]

    # ======================================
    # US LARGE CAP FALLBACK
    # ======================================

    large_cap_fallback = [
        "AAPL", "MSFT", "NVDA", "AMZN", "GOOGL",
        "META", "BRK-B", "LLY", "AVGO", "JPM",
        "WMT", "V", "MA", "XOM", "COST",
        "ORCL", "NFLX", "JNJ", "ABBV", "BAC",
        "HD", "PG", "CVX", "KO", "MRK",
        "CRM", "AMD", "PEP", "CSCO", "IBM"
    ]

    # ======================================
    # SELECT CANDIDATES
    # ======================================

    try:

        if market == "US Stocks - Large Cap":

            try:

                # Predefined Yahoo screener
                response = yf.screen(
                    "most_actives",
                    count=250
                )

                candidates = response.get("quotes", [])

                # Sort by market capitalization
                candidates = sorted(
                    candidates,
                    key=lambda x: x.get(
                        "intradaymarketcap", 0
                    ) or 0,
                    reverse=True
                )

                if not candidates:
                    raise Exception("Empty Yahoo response")

            except Exception:

                candidates = [
                    {"symbol": ticker}
                    for ticker in large_cap_fallback
                ]

        elif market == "US Stocks - High Dividend":

            candidates = [
                {"symbol": ticker}
                for ticker in high_dividend_stocks
            ]

        elif market == "US ETFs":

            candidates = [
                {"symbol": ticker}
                for ticker in us_etfs
            ]

        elif market == "Indonesia Stocks":

            candidates = [
                {"symbol": ticker}
                for ticker in indonesia_stocks
            ]

        else:
            return []

        # ==================================
        # REMOVE DUPLICATES
        # ==================================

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

        if history.empty or "Close" not in history.columns:
            return None

        history = history.dropna(
            subset=["Close"]
        ).copy()

        if history.empty:
            return None

        # Normalize dates
        history.index = pd.to_datetime(history.index)

        if history.index.tz is not None:
            history.index = history.index.tz_localize(None)

        history = history.sort_index()

        # ==================================
        # CURRENT PRICE
        # ==================================

        price = safe_float(
            history["Close"].iloc[-1]
        )

        if price is None or price <= 0:
            return None

        # ==================================
        # YTD PRICE PERFORMANCE
        # ==================================

        ytd_return = None

        try:

            latest_date = history.index[-1]
            data_year = latest_date.year

            year_start = pd.Timestamp(
                year=data_year,
                month=1,
                day=1
            )

            previous_data = history[
                history.index < year_start
            ]

            current_data = history[
                history.index >= year_start
            ]

            previous_data = previous_data.dropna(
                subset=["Close"]
            )

            current_data = current_data.dropna(
                subset=["Close"]
            )

            if (
                not previous_data.empty
                and not current_data.empty
            ):

                previous_close = safe_float(
                    previous_data["Close"].iloc[-1]
                )

                current_close = safe_float(
                    current_data["Close"].iloc[-1]
                )

                if (
                    previous_close is not None
                    and current_close is not None
                    and previous_close > 0
                ):

                    ytd_return = (
                        current_close / previous_close - 1
                    ) * 100

        except Exception:
            ytd_return = None

        # ==================================
        # TTM DIVIDEND - LAST 365 DAYS
        # ==================================

        if "Dividends" not in history.columns:
            return None

        latest_day = history.index[-1].date()

        cutoff = latest_day - timedelta(days=365)

        ttm_mask = [
            cutoff <= d <= latest_day
            for d in history.index.date
        ]

        ttm_history = history.loc[ttm_mask]

        ttm_dividends = (
            ttm_history["Dividends"].fillna(0)
        )

        ttm_dividend = safe_float(
            ttm_dividends.sum()
        )

        if (
            ttm_dividend is None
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

            median_payment = safe_float(
                all_dividends.median()
            )

            largest_payment = safe_float(
                ttm_payments.max()
            )

            largest_share = (
                largest_payment / ttm_dividend
            )

            if (
                median_payment is not None
                and median_payment > 0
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

        forward_dividend = None
        forward_yield = None
        forward_source = "Unavailable"

        # 1. Yahoo official forward dividend
        for field in [
            "dividendRate",
            "forwardDividendPerShare"
        ]:

            value = safe_float(info.get(field))

            if value is not None and value > 0:

                forward_dividend = value
                forward_source = "Yahoo Forward"
                break

        # 2. Estimate using last dividend payment
        if forward_dividend is None:

            last_dividend = safe_float(
                info.get("lastDividendValue")
            )

            if last_dividend is not None and last_dividend > 0:

                if payment_count >= 10:
                    frequency = 12

                elif payment_count >= 3:
                    frequency = 4

                elif payment_count >= 2:
                    frequency = 2

                else:
                    frequency = 1

                forward_dividend = (
                    last_dividend * frequency
                )

                forward_source = "Estimated from Last Payment"

        # 3. Historical annualized estimate
        if (
            forward_dividend is None
            and ttm_dividend is not None
            and ttm_dividend > 0
            and payment_count >= 2
        ):

            forward_dividend = ttm_dividend

            forward_source = "Estimated from TTM"

        # 4. Calculate forward yield
        if (
            forward_dividend is not None
            and price > 0
        ):

            forward_yield = (
                forward_dividend / price
            ) * 100
        # ==================================
        # PAYOUT RATIO
        # ==================================

        payout_ratio = safe_float(
            info.get("payoutRatio")
        )

        if (
            payout_ratio is not None
            and payout_ratio >= 0
        ):

            payout_ratio *= 100

        else:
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

            "TTM Dividend": ttm_dividend,

            "TTM Yield (%)": ttm_yield,

            "YTD Return (%)": ytd_return,

            "Forward Dividend": forward_dividend,

            "Forward Yield (%)": forward_yield,
            "Forward Source": forward_source,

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
        "US Stocks - Large Cap",
        "US Stocks - High Dividend",
        "US ETFs",
        "Indonesia Stocks"
    ],
    horizontal=True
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

            # Indonesia ticker normalization
            if market == "Indonesia Stocks":

                if not ticker.endswith(".JK"):
                    ticker += ".JK"

            # Exclude preferred shares
            if market.startswith("US Stocks"):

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

            st.subheader(
                "🏆 Top Dividend Results"
            )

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
                "Pola pembayaran adalah indikasi otomatis, "
                "bukan konfirmasi resmi dividen spesial."
            )

            # ==================================
            # DIVIDEND PATTERN SUMMARY
            # ==================================

            st.subheader(
                "Dividend Pattern Summary"
            )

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

            st.subheader(
                "📊 Dividend Ranking"
            )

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
# YAHOO CONNECTION DIAGNOSTIC
# ==========================================

with st.expander("Yahoo Finance Connection Test"):

    if st.button("Test Yahoo Connection"):

        try:
            test = yf.Ticker("AAPL").history(period="5d")

            if not test.empty:
                st.success("Yahoo Price History: CONNECTED")
                st.write(test.tail())
            else:
                st.warning("Yahoo returned empty data.")

        except Exception as e:
            st.error(f"Yahoo History Error: {e}")

        try:
            test_screen = yf.screen("most_actives")

            st.success("Yahoo Screener: CONNECTED")

        except Exception as e:
            st.error(f"Yahoo Screener Error: {e}")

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
    "Kandidat dibatasi maksimal 50 dan bukan seluruh saham "
    "atau ETF yang tersedia di pasar."
)
