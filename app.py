import streamlit as st
import concurrent.futures
import yfinance as yf
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import TimeSeriesSplit
from sklearn.metrics import accuracy_score
from xgboost import XGBClassifier

st.set_page_config(
    page_title="AI Stock Analyst",
    page_icon="📈",
    layout="wide"
)

st.title("📈 AI Stock Analyst")
st.write("Global Stock & ETF Analysis")

ticker_input = st.text_input("Masukkan kode saham atau ETF", "NVDA").upper().strip()

if ticker_input.endswith(".JK"):
    ticker = ticker_input
elif ticker_input in ["BBCA", "BBRI", "BMRI", "TLKM", "ASII", "GOTO", "BREN", "ANTM", "BRIS", "ICBP"]:
    ticker = ticker_input + ".JK"
else:
    ticker = ticker_input
st.subheader("AI Stock Scanner")

@st.cache_data(ttl=86400)
def load_us_tickers():
    base = "https://www.nasdaqtrader.com/dynamic/SymDir/"

    try:
        nasdaq = pd.read_csv(
            base + "nasdaqlisted.txt",
            sep="|",
            skipfooter=1,
            engine="python"
        )

        other = pd.read_csv(
            base + "otherlisted.txt",
            sep="|",
            skipfooter=1,
            engine="python"
        )

        nasdaq = nasdaq[
            (nasdaq["Test Issue"] == "N") &
            (nasdaq["ETF"] == "N")
        ].copy()

        other = other[
            (other["Test Issue"] == "N") &
            (other["ETF"] == "N")
        ].copy()

        nasdaq_data = pd.DataFrame({
            "Ticker": nasdaq["Symbol"],
            "name": nasdaq["Security Name"]
        })

        other_data = pd.DataFrame({
            "Ticker": other["ACT Symbol"],
            "name": other["Security Name"]
        })

        data = pd.concat(
            [nasdaq_data, other_data],
            ignore_index=True
        )

        data["Ticker"] = data["Ticker"].astype(str).str.strip()
        data["name"] = data["name"].astype(str).str.strip()

        excluded = r"Warrant|Right|Unit|Preferred|Depositary"

        data = data[
            ~data["name"].str.contains(
                excluded,
                case=False,
                na=False
            )
        ]

        data = data[
            data["Ticker"].str.fullmatch(r"[A-Z0-9.-]+", na=False)
        ]

        return data.drop_duplicates(subset=["Ticker"]).reset_index(drop=True)

    except Exception as e:
        st.error(f"Gagal mengambil database saham US: {e}")
        return pd.DataFrame()




@st.cache_data(ttl=86400)
def load_indonesia_tickers():
    url = "https://raw.githubusercontent.com/wildangunawan/Dataset-Saham-IDX/master/List%20Emiten/all.csv"

    try:
        data = pd.read_csv(url)

        data["code"] = (
            data["code"]
            .astype(str)
            .str.strip()
            .str.upper()
        )

        data = data[
            data["code"].str.fullmatch(r"[A-Z0-9]+", na=False)
        ].copy()

        data["Ticker"] = data["code"] + ".JK"

        return data.drop_duplicates(subset=["Ticker"])

    except Exception as e:
        st.error(f"Gagal mengambil database saham Indonesia: {e}")
        return pd.DataFrame()


indonesia_data = load_indonesia_tickers()

indonesia_tickers = (
    indonesia_data["Ticker"].tolist()
    if not indonesia_data.empty
    else []
)


st.write("Total ticker Indonesia:", len(indonesia_tickers))

us_data = load_us_tickers()

us_tickers = (
    us_data["Ticker"].tolist()
    if not us_data.empty
    else []
)

st.write("Total ticker US:", len(us_tickers))
scan_tickers = us_tickers + indonesia_tickers

market_choice = st.selectbox(
    "Pilih Pasar Saham",
    ["US", "Indonesia", "Semua"]
)

scan_limit = st.selectbox(
    "Jumlah saham yang dianalisis",
    [10, 25, 50, 100]
)


def sample_tickers(tickers, limit):
    if len(tickers) <= limit:
        return tickers

    if limit <= 1:
        return tickers[:1]

    indexes = [
        round(i * (len(tickers) - 1) / (limit - 1))
        for i in range(limit)
    ]

    return [tickers[i] for i in indexes]


if market_choice == "US":
    selected_tickers = sample_tickers(us_tickers, scan_limit)

elif market_choice == "Indonesia":
    selected_tickers = sample_tickers(
        indonesia_tickers,
        scan_limit
    )

else:
    us_count = (scan_limit + 1) // 2
    id_count = scan_limit // 2

    selected_tickers = (
        sample_tickers(us_tickers, us_count)
        + sample_tickers(indonesia_tickers, id_count)
    )



if st.button("Jalankan AI Stock Scanner"):

    st.info(
        f"Scanner menganalisis {len(selected_tickers)} saham."
    )

    results = []

    for symbol in selected_tickers:
        try:
            scan_data = yf.download(
                symbol,
                period="1y",
                interval="1d",
                auto_adjust=True,
                progress=False
            )

            if scan_data.empty:
                continue

            if isinstance(scan_data.columns, pd.MultiIndex):
                scan_data.columns = scan_data.columns.get_level_values(0)

            close = scan_data["Close"]
            volume = scan_data["Volume"]

            if isinstance(close, pd.DataFrame):
                close = close.iloc[:, 0]

            if isinstance(volume, pd.DataFrame):
                volume = volume.iloc[:, 0]

            close = close.dropna()
            volume = volume.reindex(close.index)

            if len(close) < 50:
                continue

            rsi_delta = close.diff()
            gain = rsi_delta.clip(lower=0).rolling(14).mean()
            loss = -rsi_delta.clip(upper=0).rolling(14).mean()

            rs = gain / loss.replace(0, float("nan"))
            rsi = 100 - (100 / (1 + rs))

            rsi = rsi.mask((loss == 0) & (gain > 0), 100)
            rsi = rsi.mask((loss == 0) & (gain == 0), 50)

            ema12 = close.ewm(span=12, adjust=False).mean()
            ema26 = close.ewm(span=26, adjust=False).mean()

            macd = ema12 - ema26
            signal = macd.ewm(span=9, adjust=False).mean()

            if len(close) < 126:
                continue
            current_price = float(close.iloc[-1])

            return_1m = (current_price / float(close.iloc[-21]) - 1) * 100
            return_3m = (current_price / float(close.iloc[-63]) - 1) * 100
            return_6m = (current_price / float(close.iloc[-126]) - 1) * 100
            if symbol not in indonesia_tickers and current_price < 5:
                continue

            current_rsi = float(rsi.iloc[-1])
            current_rsi = float(rsi.iloc[-1])
            current_macd = float(macd.iloc[-1])
            current_signal = float(signal.iloc[-1])

            ma20 = float(close.rolling(20).mean().iloc[-1])
            ma50 = float(close.rolling(50).mean().iloc[-1])

            ma200 = float(close.rolling(200).mean().iloc[-1])
            current_volume = float(volume.iloc[-1])
            volume_ma20 = float(volume.rolling(20).mean().iloc[-1])

            if symbol not in indonesia_tickers and volume_ma20 < 500000:
                continue
            values = [
                current_price, current_rsi, current_macd,
                current_signal, ma20, ma200,
                current_volume, volume_ma20
            ]

            if any(pd.isna(value) for value in values):
                continue

            if current_price <= 0 or volume_ma20 <= 0:
                continue

            score = 0

            if 50 <= current_rsi <= 65:
                score += 20
            elif 40 <= current_rsi < 50 or 65 < current_rsi <= 70:
                score += 10
            elif current_rsi > 70:
                score -= 15
            else:
                score -= 10

            if current_macd > current_signal:
                score += 25

            if current_price > ma20:
                score += 20

            if current_price > ma50:
                score += 20

            if current_price > ma200:
                score += 10
            else:
                score -= 10

            
            if current_volume > volume_ma20 * 1.5:
                score += 15
            elif current_volume > volume_ma20:
                score += 10
            else:
                score -= 5
            # Momentum jangka menengah
            if return_1m >= 5:
                score += 10
            elif return_1m > 0:
                score += 5
            else:
                score -= 5

            if return_3m >= 10:
                score += 15
            elif return_3m > 0:
                score += 10
            else:
                score -= 10

            if return_6m >= 20:
                score += 15
            elif return_6m > 0:
                score += 10
            else:
                score -= 10

            score = round(max(0, min(100, (score / 130) * 100)))
            
            if score >= 85:
                trend = "Strong Bullish"
            elif score >= 70:
                trend = "Bullish"
            elif score >= 45:
                trend = "Neutral"
            elif score >= 25:
                trend = "Bearish"
            else:
                trend = "Strong Bearish"

           
            results.append({
                "Ticker": symbol,
                "Harga": round(current_price, 2),
                "Return 1M": round(return_1m, 2),
                "Return 3M": round(return_3m, 2),
                "Return 6M": round(return_6m, 2),
                "MA200": round(ma200, 2),
                "RSI": round(current_rsi, 2),
                "MACD": round(current_macd, 2),
                "Sinyal MACD": (
                    "Bullish"
                    if current_macd > current_signal
                    else "Bearish"
                ),
                "Volume Harian": round(current_volume),
                "Volume Rata-rata 20 Hari": round(volume_ma20),
                "AI Ranking Score": score,
                
                "Trend": trend
            })

        except Exception:
            continue

    if results:
        scanner_df = pd.DataFrame(results)
        if market_choice == "US":
            if not us_data.empty:
                us_name_map = us_data.set_index("Ticker")["name"].to_dict()

                scanner_df.insert(
                    1,
                    "Nama Perusahaan",
                    scanner_df["Ticker"].map(us_name_map).fillna("-")
                )

        elif market_choice == "Indonesia":
            if not indonesia_data.empty:
                name_map = indonesia_data.set_index("Ticker")["name"].to_dict()
                board_map = indonesia_data.set_index("Ticker")["listingBoard"].to_dict()

                scanner_df.insert(
                    1,
                    "Nama Perusahaan",
                    scanner_df["Ticker"].map(name_map).fillna("-")
                )

                scanner_df.insert(
                    2,
                    "Papan",
                    scanner_df["Ticker"].map(board_map).fillna("-")
                )

        else:
            us_name_map = (
                us_data.set_index("Ticker")["name"].to_dict()
                if not us_data.empty else {}
            )

            id_name_map = (
                indonesia_data.set_index("Ticker")["name"].to_dict()
                if not indonesia_data.empty else {}
            )

            combined_name_map = {**us_name_map, **id_name_map}

            board_map = (
                indonesia_data.set_index("Ticker")["listingBoard"].to_dict()
                if not indonesia_data.empty else {}
            )

            scanner_df.insert(
                1,
                "Nama Perusahaan",
                scanner_df["Ticker"].map(combined_name_map).fillna("-")
            )

            scanner_df.insert(
                2,
                "Papan",
                scanner_df["Ticker"].map(board_map).fillna("-")
            )
        scanner_df = scanner_df.sort_values(
            by="AI Ranking Score",
            ascending=False
        ).reset_index(drop=True)

        scanner_df.insert(
            0,
            "Ranking",
            range(1, len(scanner_df) + 1)
        )

        
        bullish_df = scanner_df[
            scanner_df["Trend"].isin(["Strong Bullish", "Bullish"])
        ]

        neutral_df = scanner_df[
            scanner_df["Trend"] == "Neutral"
        ]

        bearish_df = scanner_df[
            scanner_df["Trend"].isin(["Bearish", "Strong Bearish"])
        ]

        
        def show_category(title, dataframe, key):
            st.subheader(title)

            if dataframe.empty:
                st.info("Belum ada saham dalam kategori ini.")
                return

            dataframe = dataframe.copy().reset_index(drop=True)
            dataframe["Ranking"] = range(1, len(dataframe) + 1)

            page_size = 5
            total_pages = (len(dataframe) + page_size - 1) // page_size

            page = st.number_input(
                f"Halaman {title}",
                min_value=1,
                max_value=total_pages,
                value=1,
                step=1,
                key=key
            )

            start = (page - 1) * page_size
            end = start + page_size

            page_df = dataframe.iloc[start:end]

            st.dataframe(
                page_df,
                use_container_width=True,
                hide_index=True
            )

            st.caption(
                f"Halaman {page} dari {total_pages} | "
                f"Menampilkan {len(page_df)} dari {len(dataframe)} saham"
            )

        

        show_category("🟢 Bullish Candidates", bullish_df, "bullish_page")
        show_category("🟡 Neutral Watchlist", neutral_df, "neutral_page")
        show_category("🔴 Bearish / Avoid", bearish_df, "bearish_page")



    else:
        st.warning("Data saham tidak berhasil diambil.")

stock = yf.Ticker(ticker)

info = {}

try:
    info = stock.info or {}

    st.write("DEBUG jumlah data:", len(info))
    st.write("DEBUG fundamental:", {
        "P/E": info.get("trailingPE"),
        "EPS": info.get("trailingEps"),
        "Market Cap": info.get("marketCap"),
        "Revenue": info.get("totalRevenue"),
        "Profit Margin": info.get("profitMargins")
    })

except Exception as e:
    st.error(f"Error Yahoo Finance: {e}")
if st.button("Analisis Saham"):



    with st.spinner("Mengambil data saham..."):

        data = yf.download(
            ticker,
            period="5y",
            interval="1d",
            auto_adjust=True,
            progress=False
        )

        if data.empty:
            st.error("Data tidak ditemukan. Periksa kode saham.")

        else:
            if isinstance(data.columns, pd.MultiIndex):
                data.columns = data.columns.get_level_values(0)
            data = data.dropna(subset=["Close"])

            if len(data) < 2:
                st.error("Data harga tidak cukup untuk dianalisis.")
                st.stop()
            latest_price = data["Close"].iloc[-1]
            previous_price = data["Close"].iloc[-2]

            data["MA_20"] = data["Close"].rolling(window=20).mean()
            data["MA_50"] = data["Close"].rolling(window=50).mean()
            data["Return"] = data["Close"].pct_change()
            data["Volatility"] = data["Return"].rolling(window=20).std()
            data["Volume_Change"] = data["Volume"].pct_change()
            data["Volume_MA20"] = data["Volume"].rolling(window=20).mean()
            data["MA_Ratio"] = data["Close"] / data["MA_20"]

            next_close = data["Close"].shift(-1)

            data["Target"] = (
                (next_close > data["Close"])
                .where(next_close.notna())
            )
            
            delta = data["Close"].diff()

            gain = delta.clip(lower=0)
            loss = -delta.clip(upper=0)

            avg_gain = gain.rolling(window=14).mean()
            avg_loss = loss.rolling(window=14).mean()

            rs = avg_gain / avg_loss

            data["RSI"] = 100 - (100 / (1 + rs))
            ema_12 = data["Close"].ewm(span=12, adjust=False).mean()
            ema_26 = data["Close"].ewm(span=26, adjust=False).mean()

            data["MACD"] = ema_12 - ema_26
            data["Signal"] = data["MACD"].ewm(span=9, adjust=False).mean()
            data["Histogram"] = data["MACD"] - data["Signal"]
            change = (
                (latest_price - previous_price)
                / previous_price
            ) * 100

            st.subheader(f"Hasil Analisis {ticker.upper()}")

            col1, col2 = st.columns(2)

            col1.metric(
                "Harga Terakhir",
                f"${latest_price:.2f}"
            )

            col2.metric(
                "Perubahan Harian",
                f"{change:.2f}%",
                f"{change:.2f}%"
            )
            st.subheader("Fundamental Analysis")

            pe_ratio = info.get("trailingPE")

            if pe_ratio is not None:
                st.metric("P/E Ratio", f"{pe_ratio:.2f}")
            else:
                st.info("P/E Ratio tidak tersedia")
            eps = info.get("trailingEps")

            if eps is not None:
                st.metric("EPS", f"${eps:.2f}")
            else:
                st.info("EPS tidak tersedia")
            market_cap = info.get("marketCap")

            if market_cap is not None:
                st.metric(
                    "Market Cap",
                    f"${market_cap:,.0f}"
                )
            else:
                st.info("Market Cap tidak tersedia")
            revenue = info.get("totalRevenue")

            if revenue is not None:
                st.metric(
                    "Revenue",
                    f"${revenue:,.0f}"
                )
            else:
                st.info("Revenue tidak tersedia")
            profit_margin = info.get("profitMargins")

            if profit_margin is not None:
                st.metric(
                    "Profit Margin",
                    f"{profit_margin * 100:.2f}%"
                )
            else:
                st.info("Profit Margin tidak tersedia")
            
            st.subheader("Indikator RSI")

            latest_rsi = data["RSI"].iloc[-1]

            st.metric("RSI (14)", f"{latest_rsi:.2f}")

            if latest_rsi > 70:
                st.warning("Kondisi Overbought")

            elif latest_rsi < 30:
                  st.success("Kondisi Oversold")

            else:
                st.info("RSI berada di area netral")


            st.subheader("Indikator MACD")
            st.subheader("AI Prediction - Random Forest")

            features = [
                "Return",
                "Volatility",
                "MA_Ratio",
                "RSI",
                "MACD",
                "Volume_Change",
                "Volume_MA20"
            ]

            ml_data = data.dropna(subset=features + ["Target"]).copy()
            ml_data["Target"] = ml_data["Target"].astype(int)
            
            if len(ml_data) > 100:

                X = ml_data[features]
                y = ml_data["Target"]
                tscv = TimeSeriesSplit(n_splits=5)

                fold_accuracies = []
                xgb_fold_accuracies = []
                
                for train_index, test_index in tscv.split(X):
                    X_train_fold = X.iloc[train_index]
                    X_test_fold = X.iloc[test_index]

                    y_train_fold = y.iloc[train_index]
                    y_test_fold = y.iloc[test_index]

                    fold_model = RandomForestClassifier(
                       n_estimators=500,
                       max_depth=8,
                       min_samples_split=10,
                       min_samples_leaf=5,
                       max_features="sqrt",
                       class_weight="balanced",
                       random_state=42,
                       n_jobs=-1
                    )

                    fold_model.fit(X_train_fold, y_train_fold)

                    fold_predictions = fold_model.predict(X_test_fold)

                    fold_accuracy = accuracy_score(
                        y_test_fold,
                        fold_predictions
                    )

                    fold_accuracies.append(fold_accuracy)
                    xgb_fold_model = XGBClassifier(
                        n_estimators=300,
                        max_depth=3,
                        learning_rate=0.03,
                        subsample=0.8,
                        colsample_bytree=0.8,
                        objective="binary:logistic",
                        eval_metric="logloss",
                        random_state=42,
                        n_jobs=-1
                    )

                    xgb_fold_model.fit(X_train_fold, y_train_fold)

                    xgb_fold_predictions = xgb_fold_model.predict(X_test_fold)

                    xgb_fold_accuracy = accuracy_score(
                        y_test_fold,
                        xgb_fold_predictions
                    )

                    xgb_fold_accuracies.append(xgb_fold_accuracy)
                    
                average_accuracy = sum(fold_accuracies) / len(fold_accuracies)
                xgb_average_accuracy = sum(xgb_fold_accuracies) / len(xgb_fold_accuracies)
                
                st.metric(
                    "Walk-Forward Accuracy",
                    f"{average_accuracy * 100:.2f}%"
                )
                st.metric(
                    "XGBoost Walk-Forward Accuracy",
                    f"{xgb_average_accuracy * 100:.2f}%"
                )
                
                split = int(len(ml_data) * 0.8)

                X_train = X.iloc[:split]
                X_test = X.iloc[split:]

                y_train = y.iloc[:split]
                y_test = y.iloc[split:]

                model = RandomForestClassifier(
                    n_estimators=500,
                    max_depth=8,
                    min_samples_split=10,
                    min_samples_leaf=5,
                    max_features="sqrt",
                    class_weight="balanced",
                    random_state=42,
                    n_jobs=-1
                )

                model.fit(X_train, y_train)
                xgb_model = XGBClassifier(
                    n_estimators=300,
                    max_depth=3,
                    learning_rate=0.03,
                    subsample=0.8,
                    colsample_bytree=0.8,
                    objective="binary:logistic",
                    eval_metric="logloss",
                    random_state=42,
                    n_jobs=-1
                )

                xgb_model.fit(X_train, y_train)

                xgb_predictions = xgb_model.predict(X_test)
                xgb_accuracy = accuracy_score(y_test, xgb_predictions)
                
                st.write("AI berhasil dilatih!")
                from sklearn.metrics import accuracy_score

                test_predictions = model.predict(X_test)

                accuracy = accuracy_score(
                    y_test,
                    test_predictions
                )
                st.subheader("Perbandingan Model AI")

                col1, col2 = st.columns(2)

                col1.metric(
                    "Random Forest Accuracy",
                    f"{accuracy * 100:.2f}%"
                )

                col2.metric(
                    "XGBoost Accuracy",
                    f"{xgb_accuracy * 100:.2f}%"
                )
                
                st.metric(
                    "Akurasi Model",
                    f"{accuracy * 100:.2f}%"
                )
                from sklearn.metrics import classification_report

                report = classification_report(
                    y_test,
                    test_predictions,
                    output_dict=True,
                    zero_division=0
                )

                st.subheader("Evaluasi AI")
                st.write("Precision Naik:", f"{report.get('1', {}).get('precision', 0) * 100:.2f}%")
                st.write("Recall Naik:", f"{report.get('1', {}).get('recall', 0) * 100:.2f}%")
                st.write("F1-Score Naik:", f"{report.get('1', {}).get('f1-score', 0) * 100:.2f}%")
                
                latest_data = X.iloc[[-1]]

                prediction = model.predict(latest_data)[0]

                probabilities = model.predict_proba(latest_data)[0]

                up_probability = probabilities[list(model.classes_).index(1)] * 100
                down_probability = probabilities[list(model.classes_).index(0)] * 100

                st.subheader("Hasil Prediksi AI")

                col1, col2 = st.columns(2)

                col1.metric("Probabilitas Naik", f"{up_probability:.2f}%")
                col2.metric("Probabilitas Turun", f"{down_probability:.2f}%")

                if prediction == 1:
                    st.success("AI memprediksi harga berpotensi NAIK")
                else:
                    st.warning("AI memprediksi harga berpotensi TURUN")
            
            latest_macd = data["MACD"].iloc[-1]
            latest_signal = data["Signal"].iloc[-1]

            col1, col2 = st.columns(2)

            col1.metric("MACD", f"{latest_macd:.2f}")
            col2.metric("Signal", f"{latest_signal:.2f}")

            if latest_macd > latest_signal:
                st.success("Momentum positif")
            else:
                st.warning("Momentum negatif")
            st.subheader("Grafik Harga Saham")
            
            fig, ax = plt.subplots(figsize=(12, 5))

            ax.plot(
                data.index,
                data["Close"],
                label="Harga"
            )

            ax.plot(
                data.index,
                data["MA_20"],
                label="MA 20"
            )

            ax.plot(
                data.index,
                data["MA_50"],
                label="MA 50"
            )

            ax.set_title(f"{ticker.upper()} - 1 Year")
            ax.set_ylabel("Price (USD)")
            ax.grid()
            ax.legend()

            st.pyplot(fig)

            st.subheader("Data Terbaru")
            st.dataframe(data.tail(10))
