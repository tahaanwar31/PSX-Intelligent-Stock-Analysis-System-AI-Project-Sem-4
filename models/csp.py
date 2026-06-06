"""CSP portfolio solver using backtracking search."""


def risk_to_num(risk: str) -> int:
    return {"Low": 1, "Medium": 2, "High": 3}.get(risk, 3)


def solve_csp_portfolio(stocks: list[dict], constraint: dict) -> dict:
    steps = []
    valid_solutions = []

    filtered_stocks = [
        s for s in stocks
        if (not constraint["sectors"] or s["sector"] in constraint["sectors"])
        and risk_to_num(s["riskLevel"]) <= risk_to_num(constraint["maxRisk"])
    ]

    if not filtered_stocks:
        steps.append({
            "depth": 0, "assignedWeights": {}, "valid": False,
            "message": "Zero stocks matched the sector and risk level filter. Solver terminated early.",
        })
        return {"solutions": [], "steps": steps}

    selected_stocks = filtered_stocks[:5]
    tickers = [s["ticker"] for s in selected_stocks]
    possible_weights = [0.0, 0.1, 0.2, 0.3, 0.4, 0.5, 0.6, 0.7, 0.8]

    def backtrack(stock_idx: int, current_weights: dict, current_sum: float):
        if current_sum > 1.001:
            steps.append({
                "depth": stock_idx, "assignedWeights": dict(current_weights), "valid": False,
                "message": f"Backtrack: Weight sum {current_sum * 100:.0f}% exceeds 100%. [Pruning branch]",
            })
            return

        if stock_idx == len(tickers):
            if abs(current_sum - 1.0) < 0.01:
                active = [(t, w) for t, w in current_weights.items() if w > 0]
                if len(active) < 2 or len(active) > 4:
                    steps.append({
                        "depth": stock_idx, "assignedWeights": dict(current_weights), "valid": False,
                        "message": f"Filtered: Diversification constraint failed ({len(active)} stocks; reqs: 2-4).",
                    })
                    return

                total_return = 0.0
                total_cost = 0.0
                highest_risk = 1
                allocations = []

                for ticker, weight in active:
                    stock = next(s for s in selected_stocks if s["ticker"] == ticker)
                    cost = constraint["budget"] * weight
                    total_return += weight * stock["expectedReturn"]
                    total_cost += cost
                    highest_risk = max(highest_risk, risk_to_num(stock["riskLevel"]))
                    allocations.append({
                        "ticker": ticker, "weight": weight, "cost": cost,
                        "expectedReturn": stock["expectedReturn"],
                    })

                if total_return >= constraint["minExpectedReturn"]:
                    composite_risk = {1: "Low", 2: "Medium", 3: "High"}[highest_risk]
                    fitness = total_return / highest_risk
                    valid_solutions.append({
                        "allocations": allocations,
                        "totalCost": total_cost,
                        "avgExpectedReturn": round(total_return, 2),
                        "compositeRisk": composite_risk,
                        "fitnessScore": round(fitness, 2),
                    })
                    steps.append({
                        "depth": stock_idx, "assignedWeights": dict(current_weights), "valid": True,
                        "message": (
                            f"Success: Valid portfolio found! Return: {total_return:.1f}% "
                            f"(>= {constraint['minExpectedReturn']}%)"
                        ),
                    })
                else:
                    steps.append({
                        "depth": stock_idx, "assignedWeights": dict(current_weights), "valid": False,
                        "message": (
                            f"Backtrack: Return target fails ({total_return:.1f}% < "
                            f"{constraint['minExpectedReturn']}%)"
                        ),
                    })
            elif current_sum > 0:
                steps.append({
                    "depth": stock_idx, "assignedWeights": dict(current_weights), "valid": False,
                    "message": f"Backtrack: Sum is {current_sum * 100:.0f}% (not exactly 100%)",
                })
            return

        current_ticker = tickers[stock_idx]
        for w in possible_weights:
            if current_sum + w > 1.01:
                continue
            temp_weights = dict(current_weights)
            if w > 0:
                temp_weights[current_ticker] = w
            steps.append({
                "depth": stock_idx + 1, "assignedWeights": temp_weights, "valid": True,
                "message": (
                    f"Variable assignment: {current_ticker} = {w * 100:.0f}% | "
                    f"Cumulative sum: {(current_sum + w) * 100:.0f}%"
                ),
            })
            backtrack(stock_idx + 1, temp_weights, current_sum + w)

    backtrack(0, {}, 0.0)
    sorted_solutions = sorted(valid_solutions, key=lambda s: s["fitnessScore"], reverse=True)

    return {
        "solutions": sorted_solutions[:3],
        "steps": steps[:150],
    }
