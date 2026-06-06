"""Bayesian belief network exact inference."""

PRIOR_MARKET_TREND = {"Bullish": 0.4, "Bearish": 0.3, "Neutral": 0.3}
PRIOR_DIVIDEND_HISTORY = {"High": 0.5, "Low": 0.5}

COND_VOLUME_GIVEN_TREND = {
    "Bullish": {"High": 0.8, "Low": 0.2},
    "Bearish": {"High": 0.6, "Low": 0.4},
    "Neutral": {"High": 0.4, "Low": 0.6},
}

COND_PERFORMANCE_GIVEN_ALL = {
    "Bullish_High_High": 0.95, "Bullish_High_Low": 0.85,
    "Bullish_Low_High": 0.80, "Bullish_Low_Low": 0.70,
    "Neutral_High_High": 0.75, "Neutral_High_Low": 0.60,
    "Neutral_Low_High": 0.55, "Neutral_Low_Low": 0.40,
    "Bearish_High_High": 0.45, "Bearish_High_Low": 0.30,
    "Bearish_Low_High": 0.25, "Bearish_Low_Low": 0.10,
}


def run_bayesian_inference(evidence: dict) -> dict:
    """Exact inference via variable elimination over the joint distribution."""
    sum_joint_high = 0.0
    sum_joint_low = 0.0

    markets = ["Bullish", "Bearish", "Neutral"]
    volumes = ["High", "Low"]
    dividends = ["High", "Low"]

    for m in markets:
        if evidence.get("marketTrend") and evidence["marketTrend"] != m:
            continue
        for d in dividends:
            if evidence.get("dividendHistory") and evidence["dividendHistory"] != d:
                continue
            for v in volumes:
                if evidence.get("tradingVolume") and evidence["tradingVolume"] != v:
                    continue

                p_m = PRIOR_MARKET_TREND[m]
                p_d = PRIOR_DIVIDEND_HISTORY[d]
                p_v_given_m = COND_VOLUME_GIVEN_TREND[m][v]

                key = f"{m}_{v}_{d}"
                p_s_high = COND_PERFORMANCE_GIVEN_ALL[key]
                p_s_low = 1 - p_s_high
                base_joint = p_m * p_d * p_v_given_m

                sum_joint_high += base_joint * p_s_high
                sum_joint_low += base_joint * p_s_low

    denominator = sum_joint_high + sum_joint_low
    if denominator == 0:
        return {"pHigh": 0.5, "pLow": 0.5, "explanation": "Inconsistent evidence."}

    p_high = sum_joint_high / denominator
    p_low = sum_joint_low / denominator

    num_evidence = len(evidence)
    if num_evidence == 0:
        explanation = (
            f"With zero evidence loaded, the prior probability of Stock Performance being High "
            f"represents the overall market base rates (approx. {p_high * 100:.1f}%)."
        )
    else:
        parts = []
        if evidence.get("marketTrend"):
            parts.append(f"Market is in {evidence['marketTrend']} cycle")
        if evidence.get("tradingVolume"):
            parts.append(f"Trading Volume is {evidence['tradingVolume']}")
        if evidence.get("dividendHistory"):
            parts.append(f"Stock Dividend Yield history is {evidence['dividendHistory']}")

        explanation = "Under current evidence: " + ", ".join(parts) + ". "
        if p_high > 0.75:
            explanation += (
                f"This creates a strong positive causal probability of {p_high * 100:.1f}% "
                "for a high performance outcome."
            )
        elif p_high < 0.35:
            explanation += (
                f"Under these bearish parameters, the probability of high performance falls to "
                f"{p_high * 100:.1f}%, indicating high downward trend risk."
            )
        else:
            explanation += (
                f"This results in a balanced potential with a {p_high * 100:.1f}% chance of "
                "positive stock trajectory."
            )

    return {"pHigh": round(p_high, 4), "pLow": round(p_low, 4), "explanation": explanation}
