"""K-Means clustering for PSX stock segmentation."""


def run_k_means(stocks: list[dict], k: int, max_iterations: int = 20) -> dict:
    points = [
        {
            "ticker": s["ticker"], "name": s["name"], "sector": s["sector"],
            "x": s["expectedReturn"], "y": s["peRatio"], "clusterId": -1,
        }
        for s in stocks
    ]

    xs = [p["x"] for p in points]
    ys = [p["y"] for p in points]
    min_x, max_x = min(xs), max(xs)
    min_y, max_y = min(ys), max(ys)

    centroids = []
    for i in range(k):
        ratio = i / (k - 1) if k > 1 else 0.5
        centroids.append({
            "x": min_x + ratio * (max_x - min_x),
            "y": min_y + ratio * (max_y - min_y),
        })

    iterations = 0
    centroids_changed = True

    while centroids_changed and iterations < max_iterations:
        centroids_changed = False
        iterations += 1

        for p in points:
            min_dist = float("inf")
            closest = 0
            for c_idx, c in enumerate(centroids):
                dist = (p["x"] - c["x"]) ** 2 + (p["y"] - c["y"]) ** 2
                if dist < min_dist:
                    min_dist = dist
                    closest = c_idx
            p["clusterId"] = closest

        new_centroids = []
        for c_idx in range(k):
            cluster_points = [p for p in points if p["clusterId"] == c_idx]
            if not cluster_points:
                new_centroids.append(centroids[c_idx])
            else:
                new_centroids.append({
                    "x": round(sum(p["x"] for p in cluster_points) / len(cluster_points), 2),
                    "y": round(sum(p["y"] for p in cluster_points) / len(cluster_points), 2),
                })

        for c_idx in range(k):
            if (abs(new_centroids[c_idx]["x"] - centroids[c_idx]["x"]) > 0.01 or
                    abs(new_centroids[c_idx]["y"] - centroids[c_idx]["y"]) > 0.01):
                centroids_changed = True
        centroids = new_centroids

    clusters = []
    for c_idx in range(k):
        cluster_points = [p for p in points if p["clusterId"] == c_idx]
        tickers = [p["ticker"] for p in cluster_points]
        mean_centroid = centroids[c_idx]

        name = f"Cluster {c_idx + 1}"
        description = ""
        if mean_centroid["x"] > 20 and mean_centroid["y"] > 12:
            name = "High Growth / High Valuation"
            description = "High expectation growth stocks with higher volatility (e.g. SYS)."
        elif mean_centroid["x"] > 14 and mean_centroid["y"] <= 8:
            name = "High Dividend & Solid Value"
            description = "Attractive returns at bargain P/E (e.g. OGDC/MARI)."
        elif mean_centroid["x"] < 14 and mean_centroid["y"] < 7:
            name = "Stable Dividend Payers"
            description = "Conservative defensive entities (e.g. HUBC, MCB, FFC)."
        elif mean_centroid["y"] > 15:
            name = "Speculative Utilities"
            description = "High P/E but lower returns (e.g. KEL)."
        else:
            name = "Moderate Growth & Balanced Value"
            description = "Medium risk steady earners (e.g. LUCK, PSO)."

        clusters.append({
            "id": c_idx,
            "name": name,
            "centroid": {"avgReturn": mean_centroid["x"], "avgRisk": mean_centroid["y"]},
            "tickers": tickers,
            "description": description,
        })

    return {"points": points, "centroids": centroids, "clusters": clusters}
