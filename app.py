"""
PSX Intelligent Stock Analysis and Prediction System
CS-401 Capstone AI Course Project — Python Streamlit Dashboard
Taha Anwar (24K-3033) Lead Dev  |  Hamza Atif (24K-0594) Co-Dev  —  50% / 50%
"""

import math

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import seaborn as sns
import streamlit as st

from data.deliverables import (
    COPILOT_ANSWERS,
    FILE_OWNERSHIP,
    MODULE_INFO,
    SLIDES_DATA,
    SYLLABUS_TOPICS,
    TEAM,
    VIVA_QUESTIONS,
)
from data.psx_data import (
    CORRELATION_MATRIX,
    PSX_STOCKS,
    calculate_stats,
    clean_stock_history,
    detect_outliers,
    generate_stock_history,
)
from models.bayesian import (
    COND_PERFORMANCE_GIVEN_ALL,
    COND_VOLUME_GIVEN_TREND,
    PRIOR_DIVIDEND_HISTORY,
    PRIOR_MARKET_TREND,
    run_bayesian_inference,
)
from models.clustering import run_k_means
from models.csp import solve_csp_portfolio
from models.supervised import run_supervised_evaluation
from ui.theme import (
    CHART,
    C,
    hero,
    inject_global_css,
    module_header,
    module_info_box,
    sidebar_brand,
    style_axes,
    team_card,
)


def _streamlit_runtime_active() -> bool:
    try:
        from streamlit.runtime.scriptrunner import get_script_run_ctx
        return get_script_run_ctx() is not None
    except Exception:
        return False


if __name__ == "__main__" and not _streamlit_runtime_active():
    import subprocess
    import sys

    print("\n" + "=" * 56)
    print("  PSX Intelligent Stock Analysis System")
    print("  Starting Streamlit dashboard in your browser...")
    print("  URL: http://localhost:8501")
    print("  Press Ctrl+C in this terminal to stop.")
    print("=" * 56 + "\n")
    env = {**__import__("os").environ, "STREAMLIT_BROWSER_GATHER_USAGE_STATS": "false"}
    subprocess.run(
        [sys.executable, "-m", "streamlit", "run", __file__, "--server.headless", "false"],
        env=env,
    )
    raise SystemExit(0)


# ── Page config ──────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="PSX Analytics",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded",
)

inject_global_css()

# ── Sidebar ──────────────────────────────────────────────────────────────────
with st.sidebar:
    sidebar_brand()
    st.markdown("##### Navigation")
    MENU = [
        "Overview",
        "Data Exploration",
        "Classification",
        "Clustering",
        "Belief Networks",
        "Portfolio Solver",
        "Academia",
    ]
    choice = st.radio("Module", MENU, label_visibility="collapsed")
    st.markdown("---")
    st.markdown("##### Contributors")
    st.caption(f"**{TEAM['taha']['name']}** · {TEAM['taha']['id']}")
    st.caption(f"{TEAM['taha']['role']}")
    st.caption(f"**{TEAM['hamza']['name']}** · {TEAM['hamza']['id']}")
    st.caption(f"{TEAM['hamza']['role']}")


# ══════════════════════════════════════════════════════════════════════════════
# HOME
# ══════════════════════════════════════════════════════════════════════════════
if choice == "Overview":
    hero(
        "Stock intelligence for the Pakistan exchange",
        "A five-module research platform covering data cleaning, classification, clustering, "
        "probabilistic inference, and portfolio optimization.",
    )
    module_info_box("home", MODULE_INFO)

    col1, col2 = st.columns(2)
    with col1:
        st.markdown(team_card(
            TEAM["taha"]["name"], TEAM["taha"]["id"], TEAM["taha"]["role"],
            "app.py, psx_data.py, clustering.py, csp.py, README.md",
            "Overview UI, EDA charts, K-Means, CSP solver",
            C["accent"], C["accent_light"], "TA",
        ), unsafe_allow_html=True)
    with col2:
        st.markdown(team_card(
            TEAM["hamza"]["name"], TEAM["hamza"]["id"], TEAM["hamza"]["role"],
            "supervised.py, bayesian.py, deliverables.py, requirements.txt",
            "Imputation, classification, belief networks, academia",
            C["warm"], C["warm_light"], "HA",
        ), unsafe_allow_html=True)

    st.markdown("#### Syllabus modules")
    cols = st.columns(3)
    for idx, topic in enumerate(SYLLABUS_TOPICS):
        with cols[idx % 3]:
            st.markdown(f"""
            <div class="syllabus-card">
                <p class="eyebrow" style="margin-bottom:0.5rem;">Module {idx + 1:02d}</p>
                <h4 style="font-weight:600;color:{C['ink']};margin:0 0 0.4rem 0;font-size:1rem;">
                    {topic['moduleName']}</h4>
                <p style="font-size:0.82rem;color:{C['muted']};margin:0 0 0.6rem 0;line-height:1.5;">
                    {topic['explanation'][:110]}…</p>
                <span class="tag">{topic['algorithmName']}</span>
            </div>
            """, unsafe_allow_html=True)

    st.markdown("#### Project guide")
    copilot_topic = st.selectbox(
        "Browse a topic",
        list(COPILOT_ANSWERS.keys()),
        format_func=lambda k: {
            "team": "Team & file ownership",
            "supervised": "Classification models",
            "unsupervised": "K-Means clustering",
            "bayesian": "Belief network inference",
            "csp": "Portfolio constraint solver",
        }[k],
    )
    st.markdown(f'<div class="card"><p style="margin:0;font-size:0.9rem;color:{C["ink_soft"]};line-height:1.65;">'
                f'{COPILOT_ANSWERS[copilot_topic]}</p></div>', unsafe_allow_html=True)

    st.markdown("#### Analysis pipeline")
    st.markdown("""
    <div class="pipeline-box">Raw PSX price data
        ↓
    Imputation &amp; outlier screening
        ↓
    ┌──────────────┬──────────────┐
    Classification   Clustering
        ↓                ↓
    Belief networks → Portfolio solver</div>
    """, unsafe_allow_html=True)


# ══════════════════════════════════════════════════════════════════════════════
# EDA
# ══════════════════════════════════════════════════════════════════════════════
elif choice == "Data Exploration":
    module_header("Exploratory data analysis", "eda", MODULE_INFO)
    module_info_box("eda", MODULE_INFO)

    col1, col2, col3 = st.columns(3)
    with col1:
        ticker = st.selectbox("Select Ticker", [s["ticker"] for s in PSX_STOCKS],
                              format_func=lambda t: f"{t} - {next(s['name'] for s in PSX_STOCKS if s['ticker']==t)}")
    with col2:
        impute_map = {"Linear Interpolation": "Interpolation", "Forward Fill": "ForwardFill", "Keep NaN": "None"}
        impute_label = st.radio("Missing Value Handling", list(impute_map.keys()), horizontal=True)
        impute_method = impute_map[impute_label]
    with col3:
        highlight_outliers = st.radio("Outlier Detection (IQR)", ["On (1.5 IQR)", "Off"], horizontal=True) == "On (1.5 IQR)"

    raw_history = generate_stock_history(ticker)
    cleaned = clean_stock_history(raw_history, impute_method)
    outliers = detect_outliers(cleaned)
    stats = calculate_stats(raw_history)
    stock = next(s for s in PSX_STOCKS if s["ticker"] == ticker)

    col_chart, col_stats = st.columns([2, 1])

    with col_chart:
        days = list(range(len(cleaned)))
        closes = [h["close"] for h in cleaned]
        sma20 = [h.get("sma20") for h in cleaned]
        sma50 = [h.get("sma50") for h in cleaned]

        fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(10, 6), gridspec_kw={"height_ratios": [3, 1]})
        style_axes(ax1, fig=fig)

        ax1.plot(days, closes, color=CHART["primary"], linewidth=2.2, label=f"Close ({ticker})")
        ax1.plot(days, sma20, color=CHART["secondary"], linewidth=1.5, linestyle="--", label="SMA 20")
        ax1.plot(days, sma50, color=CHART["tertiary"], linewidth=1.5, linestyle=":", label="SMA 50")

        if highlight_outliers:
            for idx in outliers["outlierIndices"]:
                ax1.scatter(idx, closes[idx], color=CHART["outlier"], s=70, zorder=5)
            ax1.axhline(outliers["lowerBound"], color=CHART["grid"], linestyle="--", alpha=0.9)
            ax1.axhline(outliers["upperBound"], color=CHART["grid"], linestyle="--", alpha=0.9)

        if impute_method != "None" and math.isnan(raw_history[11]["close"]):
            ax1.scatter(11, closes[11], color=CHART["imputed"], s=70, zorder=6, label="Imputed")

        ax1.set_title(f"{ticker} — price timeline", color=CHART["text"], fontweight="600", fontsize=11, pad=12)
        ax1.set_xlabel("Trading day")
        ax1.set_ylabel("Price (PKR)")
        ax1.legend(facecolor=CHART["bg"], edgecolor=CHART["grid"], labelcolor=CHART["text"], fontsize=8)

        volumes = [h["volume"] for h in cleaned]
        bar_colors = [
            CHART["volume_alert"] if highlight_outliers and i in outliers["outlierIndices"] else CHART["volume"]
            for i in range(len(volumes))
        ]
        ax2.bar(days, volumes, color=bar_colors, width=0.8)
        style_axes(ax2, "Trading volume")
        ax2.set_xlabel("Trading day")

        plt.tight_layout()
        st.pyplot(fig)
        plt.close()

    with col_stats:
        if highlight_outliers and outliers["outlierIndices"]:
            st.warning(f"{len(outliers['outlierIndices'])} outliers above {outliers['upperBound']:.1f}")

        m1, m2 = st.columns(2)
        m1.metric("Mean Price", f"{stats['mean']} PKR")
        m2.metric("Median Price", f"{stats['median']} PKR")
        m1.metric("Std Deviation", stats["stdDev"])
        m2.metric("Missing Logs", stats["missingCount"])
        st.metric("Min / Max", f"{stats['min']} / {stats['max']} PKR")

        st.markdown("#### Correlation Matrix")
        corr_df = pd.DataFrame(
            CORRELATION_MATRIX["matrix"],
            index=["Close", "Vol", "P/E", "DivY", "Risk"],
            columns=["Close", "Vol", "P/E", "DivY", "Risk"],
        )
        fig_c, ax_c = plt.subplots(figsize=(4, 3.5))
        sns.heatmap(corr_df, annot=True, fmt=".2f", cmap="RdYlGn", center=0,
                    ax=ax_c, cbar=False, linewidths=0.5, vmin=-1, vmax=1)
        style_axes(ax_c, "Feature correlations", fig_c)
        st.pyplot(fig_c)
        plt.close()


# ══════════════════════════════════════════════════════════════════════════════
# SUPERVISED ML
# ══════════════════════════════════════════════════════════════════════════════
elif choice == "Classification":
    module_header("Supervised classification", "supervised", MODULE_INFO)
    module_info_box("supervised", MODULE_INFO)

    c1, c2, c3 = st.columns(3)
    with c1:
        ml_ticker = st.selectbox("Feature Extraction Stock", [s["ticker"] for s in PSX_STOCKS], key="ml_ticker")
    with c2:
        task = st.selectbox("Prediction Target", ["Binary", "Multiclass"],
                            format_func=lambda t: "Next-Day Up/Down" if t == "Binary" else "Buy/Sell/Hold")
    with c3:
        train_btn = st.button("Run evaluation", type="primary")

    if train_btn or "ml_results" not in st.session_state:
        history = generate_stock_history(ml_ticker)
        st.session_state.ml_results = run_supervised_evaluation(history, task)
        st.session_state.ml_task = task

    results = st.session_state.get("ml_results", [])
    task = st.session_state.get("ml_task", "Binary")

    if results:
        best = max(results, key=lambda r: r["accuracy"])
        st.markdown(f"**Top performer:** {best['algorithm']} at {best['accuracy']*100:.1f}% accuracy")

        st.markdown("#### Model comparison")
        cols = st.columns(len(results))
        for col, r in zip(cols, results):
            is_best = r["algorithm"] == best["algorithm"]
            cls = "metric-card best" if is_best else "metric-card"
            col.markdown(f"""
            <div class="{cls}">
                <div style="font-size:0.78rem;font-weight:600;color:{C['muted']};">{r['algorithm']}</div>
                <div class="metric-value">{r['accuracy']*100:.1f}%</div>
                <div style="font-size:0.75rem;color:{C['muted']};">accuracy</div>
                <div style="font-size:0.72rem;color:{C['muted']};margin-top:6px;">
                    P {r['precision']*100:.0f}% · R {r['recall']*100:.0f}% · F1 {r['f1Score']*100:.0f}%
                </div>
            </div>
            """, unsafe_allow_html=True)

        selected_alg = st.selectbox("Inspect Confusion Matrix", [r["algorithm"] for r in results])
        metrics = next(r for r in results if r["algorithm"] == selected_alg)
        cm = np.array(metrics["confusionMatrix"])

        fig, ax = plt.subplots(figsize=(5, 4))
        sns.heatmap(cm, annot=True, fmt="d", cmap="YlGn", cbar=False, ax=ax, linewidths=0.5)
        style_axes(ax, f"Confusion matrix — {selected_alg}", fig)
        ax.set_ylabel("True Label")
        ax.set_xlabel("Predicted Label")
        st.pyplot(fig)
        plt.close()
    else:
        st.info("Select a stock and target, then click **Run evaluation**.")


# ══════════════════════════════════════════════════════════════════════════════
# UNSUPERVISED
# ══════════════════════════════════════════════════════════════════════════════
elif choice == "Clustering":
    module_header("Unsupervised clustering", "unsupervised", MODULE_INFO)
    module_info_box("unsupervised", MODULE_INFO)

    k_val = st.slider("Cluster Count (K)", 2, 5, 3)
    result = run_k_means(PSX_STOCKS, k_val)

    col_plot, col_info = st.columns([2, 1])

    with col_plot:
        fig, ax = plt.subplots(figsize=(8, 5))
        style_axes(ax, fig=fig)

        for p in result["points"]:
            c = CHART["clusters"][p["clusterId"] % len(CHART["clusters"])]
            ax.scatter(p["y"], p["x"], c=c, s=140, edgecolors=C["surface"], linewidths=1.2, alpha=0.92)
            ax.text(p["y"] + 0.3, p["x"] + 0.35, p["ticker"], color=CHART["text"], fontsize=9)

        for i, cent in enumerate(result["centroids"]):
            ax.scatter(cent["y"], cent["x"], color=C["warm"], marker="X", s=200,
                       edgecolors=C["surface"], linewidths=1.5, zorder=10,
                       label="Centroids" if i == 0 else "")

        ax.set_title(f"Return vs P/E segmentation (K={k_val})", color=CHART["text"], fontweight="600", fontsize=11, pad=12)
        ax.set_xlabel("P/E ratio")
        ax.set_ylabel("Expected return %")
        ax.legend(facecolor=CHART["bg"], edgecolor=CHART["grid"], fontsize=8)
        st.pyplot(fig)
        plt.close()

    with col_info:
        st.markdown("#### Segments")
        for cl in result["clusters"]:
            st.markdown(f"""
            <div class="cluster-card">
                <h5 style="margin:0 0 0.35rem 0;font-weight:600;color:{C['ink']};">{cl['name']}</h5>
                <p style="font-size:0.82rem;color:{C['muted']};margin:0 0 0.4rem 0;">
                    {', '.join(cl['tickers'])}</p>
                <p style="font-size:0.78rem;color:{C['ink_soft']};margin:0;">
                    Avg return {cl['centroid']['avgReturn']:.1f}% · Avg P/E {cl['centroid']['avgRisk']:.1f}x<br>
                    {cl['description']}</p>
            </div>
            """, unsafe_allow_html=True)


# ══════════════════════════════════════════════════════════════════════════════
# BAYESIAN
# ══════════════════════════════════════════════════════════════════════════════
elif choice == "Belief Networks":
    module_header("Bayesian belief networks", "bayesian", MODULE_INFO)
    module_info_box("bayesian", MODULE_INFO)

    c1, c2, c3 = st.columns(3)
    with c1:
        market = st.selectbox("Market Trend (M)", ["None", "Bullish", "Bearish", "Neutral"])
    with c2:
        volume = st.selectbox("Trading Volume (V)", ["None", "High", "Low"])
    with c3:
        dividend = st.selectbox("Dividend History (D)", ["None", "High", "Low"])

    evidence = {}
    if market != "None":
        evidence["marketTrend"] = market
    if volume != "None":
        evidence["tradingVolume"] = volume
    if dividend != "None":
        evidence["dividendHistory"] = dividend

    inference = run_bayesian_inference(evidence)

    col_out, col_cpt = st.columns([1, 2])
    with col_out:
        st.metric("P(Performance = High | Evidence)", f"{inference['pHigh']:.1%}")
        st.progress(inference["pHigh"])
        st.metric("P(Performance = Low | Evidence)", f"{inference['pLow']:.1%}")
        st.info(inference["explanation"])

    with col_cpt:
        cpt_view = st.selectbox("Conditional Probability Table", ["Market P(M)", "Dividend P(D)",
                                                                   "Volume P(V|M)", "Performance P(S|M,V,D)"])
        if cpt_view == "Market P(M)":
            st.table(pd.DataFrame(list(PRIOR_MARKET_TREND.items()), columns=["State", "P(M)"]))
        elif cpt_view == "Dividend P(D)":
            st.table(pd.DataFrame(list(PRIOR_DIVIDEND_HISTORY.items()), columns=["State", "P(D)"]))
        elif cpt_view == "Volume P(V|M)":
            rows = [{"Market": k, "P(High)": v["High"], "P(Low)": v["Low"]}
                    for k, v in COND_VOLUME_GIVEN_TREND.items()]
            st.table(pd.DataFrame(rows))
        else:
            rows = []
            for key, prob in COND_PERFORMANCE_GIVEN_ALL.items():
                parts = key.split("_")
                rows.append({"Trend": parts[0], "Volume": parts[1], "Dividend": parts[2],
                             "P(High)": prob})
            st.dataframe(pd.DataFrame(rows), use_container_width=True, height=200)

    st.markdown("#### Network structure")
    st.markdown("""
    <div class="pipeline-box">Market trend (M)
        ↓
    Trading volume (V) ──→ Stock performance (S) ←── Dividend history (D)</div>
    """, unsafe_allow_html=True)


# ══════════════════════════════════════════════════════════════════════════════
# CSP
# ══════════════════════════════════════════════════════════════════════════════
elif choice == "Portfolio Solver":
    module_header("Portfolio constraint solver", "csp", MODULE_INFO)
    module_info_box("csp", MODULE_INFO)

    sectors = list({s["sector"] for s in PSX_STOCKS})
    c1, c2, c3, c4 = st.columns(4)
    with c1:
        budget = st.number_input("Budget (PKR)", 50000, 2000000, 300000, step=50000)
    with c2:
        max_risk = st.selectbox("Max Risk", ["Low", "Medium", "High"])
    with c3:
        min_return = st.slider("Min Expected Return %", 8, 24, 15)
    with c4:
        solve_btn = st.button("Find allocations", type="primary")

    selected_sectors = st.multiselect("Allowed Sectors", sectors, default=sectors)

    if solve_btn or "csp_result" not in st.session_state:
        constraint = {
            "budget": budget, "maxRisk": max_risk,
            "sectors": selected_sectors, "minExpectedReturn": min_return,
        }
        st.session_state.csp_result = solve_csp_portfolio(PSX_STOCKS, constraint)

    csp = st.session_state.get("csp_result", {"solutions": [], "steps": []})

    col_sol, col_log = st.columns([2, 1])
    with col_sol:
        st.markdown(f"#### Valid allocations ({len(csp['solutions'])} found)")
        if csp["solutions"]:
            for idx, sol in enumerate(csp["solutions"]):
                st.markdown(f"**Option #{idx+1}** — Return: {sol['avgExpectedReturn']:.1f}% | "
                            f"Risk: {sol['compositeRisk']} | F-Score: {sol['fitnessScore']:.2f}")
                rows = [{
                    "Ticker": a["ticker"],
                    "Weight": f"{a['weight']*100:.0f}%",
                    "Cost (PKR)": f"{a['cost']:,.0f}",
                    "Return %": a["expectedReturn"],
                } for a in sol["allocations"]]
                st.dataframe(pd.DataFrame(rows), use_container_width=True)
        else:
            st.warning("No portfolios satisfy constraints. Try relaxing sectors or return hurdle.")

    with col_log:
        st.markdown("#### Search trace")
        log_text = "\n".join(f"[depth {s['depth']}] {s['message']}" for s in csp["steps"][:50])
        st.text_area("Backtracking log", log_text, height=300, label_visibility="collapsed")


# ══════════════════════════════════════════════════════════════════════════════
# ACADEMIA & EXPORTERS
# ══════════════════════════════════════════════════════════════════════════════
elif choice == "Academia":
    module_header("Academia & project resources", "academia", MODULE_INFO)
    module_info_box("academia", MODULE_INFO)
    tab_report, tab_files, tab_slides, tab_viva = st.tabs(
        ["Project Report", "File Ownership", "Defense Slides", "Viva Q&A"]
    )

    with tab_report:
        st.markdown(f"""
        ### PSX Intelligent Stock Analysis and Prediction System
        **Course:** CS-401 Artificial Intelligence Capstone Project  
        **{TEAM['taha']['name']}** ({TEAM['taha']['id']}) — {TEAM['taha']['role']}  
        **{TEAM['hamza']['name']}** ({TEAM['hamza']['id']}) — {TEAM['hamza']['role']}  
        **Division:** Equal 50% / 50%
        """)
        st.markdown("#### Abstract")
        st.write(
            "A multi-algorithmic framework for the Pakistan Stock Exchange spanning EDA, supervised "
            "classification, K-Means clustering, Bayesian belief networks, and CSP portfolio optimization — "
            "implemented in Python with a Streamlit dashboard."
        )
        st.markdown("#### Module Division")
        division = pd.DataFrame([
            {"Module": "EDA & Imputation", "Author": "Both", "Details": "Hamza: interpolation  |  Taha: outliers & stats"},
            {"Module": "Supervised ML", "Author": f"{TEAM['hamza']['name']} ({TEAM['hamza']['id']})", "Details": "4 classifiers from scratch"},
            {"Module": "K-Means Clustering", "Author": f"{TEAM['taha']['name']} ({TEAM['taha']['id']})", "Details": "Return vs P/E segmentation"},
            {"Module": "Bayesian Networks", "Author": f"{TEAM['hamza']['name']} ({TEAM['hamza']['id']})", "Details": "Exact variable elimination"},
            {"Module": "CSP Optimizer", "Author": f"{TEAM['taha']['name']} ({TEAM['taha']['id']})", "Details": "DFS backtracking solver"},
        ])
        st.dataframe(division, use_container_width=True, hide_index=True)
        st.markdown("#### Full Report")
        st.info("Download the complete Word report: `PSX_Intelligent_Stock_Analysis_Project_Report.doc` in the project folder.")
        st.markdown("#### Run Locally")
        st.code("pip install -r requirements.txt\nstreamlit run app.py", language="bash")

    with tab_files:
        st.markdown("#### Source File Ownership (50% / 50%)")
        st.dataframe(pd.DataFrame(FILE_OWNERSHIP), use_container_width=True, hide_index=True)
        st.markdown("Each file documents **what it does**, **technologies used**, and **why** it exists — see the Word report Section 3.")

    with tab_slides:
        if "slide_idx" not in st.session_state:
            st.session_state.slide_idx = 0
        slide = SLIDES_DATA[st.session_state.slide_idx]
        st.markdown(f"**Slide {st.session_state.slide_idx + 1} of {len(SLIDES_DATA)}**")
        st.markdown(f"### {slide['title']}")
        st.caption(slide["sub"])
        for bullet in slide["bullets"]:
            st.markdown(f"- {bullet}")
        bc1, bc2 = st.columns(2)
        if bc1.button("◀ Previous", disabled=st.session_state.slide_idx == 0):
            st.session_state.slide_idx -= 1
            st.rerun()
        if bc2.button("Next ▶", disabled=st.session_state.slide_idx >= len(SLIDES_DATA) - 1):
            st.session_state.slide_idx += 1
            st.rerun()

    with tab_viva:
        for idx, item in enumerate(VIVA_QUESTIONS):
            with st.expander(f"Q{idx+1}: {item['question']} [{item['topic']}]"):
                st.write(item["answer"])
