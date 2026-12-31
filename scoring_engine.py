
import numpy as np
import pandas as pd


WEIGHTS = {
    "Fundamental": 35,
    "Technical": 30,
    "Valuation": 20,
    "Analyst Sentiment": 15
}


def average_score(scores):
    valid = [x for x in scores if x is not None and np.isfinite(x)]
    return float(np.mean(valid)) if valid else None


def fundamental_score(info):
    scores = []

    def add(value, rules):
        if value is None:
            return
        for threshold, points in rules:
            if value >= threshold:
                scores.append(points)
                return
        scores.append(20)

    add(info.get("revenueGrowth"), [
        (0.20, 100), (0.10, 80), (0.03, 60), (0, 40)
    ])

    add(info.get("profitMargins"), [
        (0.20, 100), (0.10, 80), (0.05, 60), (0, 40)
    ])

    add(info.get("returnOnEquity"), [
        (0.20, 100), (0.15, 80), (0.08, 60), (0, 40)
    ])

    add(info.get("earningsGrowth"), [
        (0.20, 100), (0.10, 80), (0, 60), (-0.10, 40)
    ])

    debt = info.get("debtToEquity")
    if debt is not None:
        scores.append(
            100 if debt < 30 else
            80 if debt < 60 else
            60 if debt < 100 else
            40 if debt < 200 else 20
        )

    return average_score(scores)


def valuation_score(info):
    scores = []

    pe = info.get("forwardPE") or info.get("trailingPE")
    if pe is not None and pe > 0:
        scores.append(
            100 if pe < 12 else
            80 if pe < 18 else
            60 if pe < 25 else
            40 if pe < 35 else 20
        )

    pb = info.get("priceToBook")
    if pb is not None and pb > 0:
        scores.append(
            100 if pb < 1.5 else
            80 if pb < 3 else
            60 if pb < 5 else
            40 if pb < 8 else 20
        )

    ps = info.get("priceToSalesTrailing12Months")
    if ps is not None and ps > 0:
        scores.append(
            100 if ps < 2 else
            80 if ps < 4 else
            60 if ps < 7 else
            40 if ps < 10 else 20
        )

    return average_score(scores)


def technical_score(history):
    if history is None or len(history) < 50:
        return None

    close = history["Close"].dropna()

    if len(close) < 50:
        return None

    scores = []

    ma20 = close.rolling(20).mean().iloc[-1]
    ma50 = close.rolling(50).mean().iloc[-1]

    if pd.notna(ma20):
        scores.append(100 if close.iloc[-1] > ma20 else 20)

    if pd.notna(ma50):
        scores.append(100 if close.iloc[-1] > ma50 else 20)

    if len(close) >= 200:
        ma200 = close.rolling(200).mean().iloc[-1]
        if pd.notna(ma200):
            scores.append(100 if close.iloc[-1] > ma200 else 20)

    delta = close.diff()
    gain = delta.clip(lower=0).rolling(14).mean()
    loss = -delta.clip(upper=0).rolling(14).mean()
    rs = gain / loss.replace(0, np.nan)
    rsi = (100 - (100 / (1 + rs))).iloc[-1]

    if pd.notna(rsi):
        scores.append(
            100 if 45 <= rsi <= 65 else
            70 if 35 <= rsi < 45 or 65 < rsi <= 70 else
            30
        )

    ema12 = close.ewm(span=12, adjust=False).mean()
    ema26 = close.ewm(span=26, adjust=False).mean()
    macd = ema12 - ema26
    signal = macd.ewm(span=9, adjust=False).mean()

    scores.append(100 if macd.iloc[-1] > signal.iloc[-1] else 20)

    return average_score(scores)


def analyst_score(info):
    mean = info.get("recommendationMean")

    if mean is None or not 1 <= mean <= 5:
        return None

    return float((5 - mean) * 25)


def generate_analysis(ticker, market, info, history):
    if ticker.strip().upper() == "SGOV":
        return {
            "scores": {},
            "overall_score": None,
            "recommendation": "HOLD",
            "confidence": "Special Classification",
            "reason": "SGOV diklasifikasikan sebagai cash equivalent."
        }

    scores = {
        "Fundamental": fundamental_score(info),
        "Technical": technical_score(history),
        "Valuation": valuation_score(info),
        "Analyst Sentiment": analyst_score(info)
    }

    available = {
        name: score
        for name, score in scores.items()
        if score is not None
    }

    if not available:
        return {
            "scores": scores,
            "overall_score": None,
            "recommendation": "N/A",
            "confidence": "Low",
            "reason": "Data belum cukup untuk menghitung rekomendasi."
        }

    total_weight = sum(WEIGHTS[name] for name in available)

    overall = sum(
        score * WEIGHTS[name]
        for name, score in available.items()
    ) / total_weight

    if overall >= 85:
        recommendation = "STRONG BUY"
    elif overall >= 70:
        recommendation = "BUY"
    elif overall >= 45:
        recommendation = "HOLD"
    elif overall >= 30:
        recommendation = "SELL"
    else:
        recommendation = "STRONG SELL"

    if total_weight >= 85:
        confidence = "High"
    elif total_weight >= 60:
        confidence = "Medium"
    else:
        confidence = "Low"

    return {
        "scores": scores,
        "overall_score": round(overall, 2),
        "recommendation": recommendation,
        "confidence": confidence,
        "reason": (
            f"Skor gabungan {overall:.2f}/100 "
            f"dengan {len(available)} komponen tersedia."
        )
    }
