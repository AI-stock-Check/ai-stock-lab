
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

        history = history.dropna(subset=["Close"]).copy()

        if history.empty:
            return None

        # Normalize date index
        history.index = pd.to_datetime(history.index)

        if history.index.tz is not None:
            history.index = history.index.tz_localize(None)

        history = history.sort_index()

        # ==================================
        # CURRENT PRICE
        # ==================================

        price = float(history["Close"].iloc[-1])

        if not np.isfinite(price) or price <= 0:
            return None

        # ==================================
        # YTD PRICE PERFORMANCE
        # Use latest available data year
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

            # Last available closing price before this year
            previous_data = history[
                history.index < year_start
            ]

            # Closing prices during the latest data year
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

                previous_close = float(
                    previous_data["Close"].iloc[-1]
                )

                current_close = float(
                    current_data["Close"].iloc[-1]
                )

                if (
                    np.isfinite(previous_close)
                    and np.isfinite(current_close)
                    and previous_close > 0
                ):

                    ytd_return = (
                        (current_close / previous_close) - 1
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

        history_dates = history.index.date

        ttm_mask = [
            cutoff <= d <= latest_day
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
