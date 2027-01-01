def generate_analysis(ticker, market, info, history, etf_data=None):

    if ticker.strip().upper() == "SGOV":
        return {
            "scores": {},
            "overall_score": None,
            "recommendation": "HOLD",
            "confidence": "Special Classification",
            "reason": "SGOV diklasifikasikan sebagai cash equivalent."
        }

    if not isinstance(info, dict):
        info = {}

    if not isinstance(etf_data, dict):
        etf_data = {}

    if market == "US ETFs":
        scores = {
            "ETF Quality": etf_quality_score(etf_data),
            "ETF Valuation": etf_valuation_score(info),
            "ETF Performance": etf_performance_score(etf_data),
            "Personal Market Strategy": etf_market_strategy_score(info, history)
        }

        weights = {
            "ETF Quality": 23.33,
            "ETF Valuation": 23.33,
            "ETF Performance": 23.34,
            "Personal Market Strategy": 30
        }

    else:
        scores = {
            "Fundamental": fundamental_score(info),
            "Technical": technical_score(history),
            "Valuation": valuation_score(info),
            "Analyst Sentiment": analyst_score(info)
        }

        weights = STOCK_WEIGHTS

    overall, recommendation, confidence = score_result(
        scores, weights
    )

    return {
        "scores": scores,
        "overall_score": overall,
        "recommendation": recommendation,
        "confidence": confidence,
        "reason": (
            f"Skor gabungan {overall:.2f}/100 "
            f"dari {sum(v is not None for v in scores.values())} "
            "komponen tersedia."
            if overall is not None else
            "Data belum cukup untuk menghitung rekomendasi."
        )
    }
