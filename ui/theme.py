"""Runway-inspired design system — warm, editorial, corporate with playful accents."""

import streamlit as st

# ── Palette (no neon-green AI slop) ──────────────────────────────────────────
C = {
    "bg": "#F7F5F0",
    "surface": "#FFFFFF",
    "surface_alt": "#F0EDE6",
    "ink": "#141414",
    "ink_soft": "#3D3D3D",
    "muted": "#7A7670",
    "border": "#E3DFD6",
    "accent": "#2C4A3E",
    "accent_light": "#E8F0EC",
    "warm": "#C4694A",
    "warm_light": "#FBF0EB",
    "blue": "#3D5A80",
    "blue_light": "#EEF2F7",
    "chart_grid": "#E8E4DC",
    "shadow": "0 1px 2px rgba(20,20,20,0.04), 0 8px 24px rgba(20,20,20,0.06)",
}

CHART = {
    "bg": "#FAFAF8",
    "primary": "#2C4A3E",
    "secondary": "#C4694A",
    "tertiary": "#3D5A80",
    "quaternary": "#8B6F5E",
    "outlier": "#B54A4A",
    "imputed": "#3D5A80",
    "volume": "#C8C2B8",
    "volume_alert": "#C4694A",
    "text": "#3D3D3D",
    "grid": "#E8E4DC",
    "clusters": ["#2C4A3E", "#3D5A80", "#C4694A", "#8B6F5E", "#5A7A6A"],
}


def inject_global_css():
    st.markdown(f"""
    <link rel="preconnect" href="https://fonts.googleapis.com">
    <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
    <link href="https://fonts.googleapis.com/css2?family=DM+Sans:ital,opsz,wght@0,9..40,400;0,9..40,500;0,9..40,600;0,9..40,700;1,9..40,400&family=Instrument+Serif:ital@0;1&display=swap" rel="stylesheet">
    <style>
        .stApp {{
            background-color: {C['bg']};
            font-family: 'DM Sans', 'Segoe UI', system-ui, sans-serif;
            color: {C['ink']};
        }}
        h1, h2, h3, h4, h5, h6, p, li, span, label {{
            font-family: 'DM Sans', 'Segoe UI', system-ui, sans-serif !important;
        }}
        .block-container {{
            padding-top: 2.5rem;
            max-width: 1100px;
        }}
        /* Sidebar */
        section[data-testid="stSidebar"] {{
            background-color: {C['surface']};
            border-right: 1px solid {C['border']};
        }}
        section[data-testid="stSidebar"] .stMarkdown h3 {{
            font-size: 0.75rem;
            letter-spacing: 0.08em;
            text-transform: uppercase;
            color: {C['muted']};
            font-weight: 600;
        }}
        /* Buttons */
        .stButton > button {{
            background: {C['ink']} !important;
            color: white !important;
            border: none !important;
            border-radius: 8px !important;
            font-family: 'DM Sans', sans-serif !important;
            font-weight: 600 !important;
            font-size: 0.875rem !important;
            padding: 0.55rem 1.25rem !important;
            transition: background 0.15s ease;
        }}
        .stButton > button:hover {{
            background: {C['accent']} !important;
        }}
        /* Inputs */
        .stSelectbox > div > div, .stMultiSelect > div > div,
        .stNumberInput > div > div, .stTextInput > div > div {{
            border-radius: 8px !important;
            border-color: {C['border']} !important;
            background: {C['surface']} !important;
        }}
        /* Metrics */
        div[data-testid="stMetric"] {{
            background: {C['surface']};
            border: 1px solid {C['border']};
            border-radius: 12px;
            padding: 1rem 1.1rem;
            box-shadow: {C['shadow']};
        }}
        div[data-testid="stMetric"] label {{
            color: {C['muted']} !important;
            font-size: 0.78rem !important;
            font-weight: 500 !important;
        }}
        div[data-testid="stMetric"] div[data-testid="stMetricValue"] {{
            color: {C['ink']} !important;
            font-weight: 700 !important;
        }}
        /* Tabs */
        .stTabs [data-baseweb="tab-list"] {{
            gap: 0;
            border-bottom: 1px solid {C['border']};
        }}
        .stTabs [data-baseweb="tab"] {{
            font-family: 'DM Sans', sans-serif;
            font-weight: 500;
            color: {C['muted']};
        }}
        .stTabs [aria-selected="true"] {{
            color: {C['ink']} !important;
            border-bottom: 2px solid {C['accent']} !important;
        }}
        /* Dataframes */
        .stDataFrame {{
            border: 1px solid {C['border']};
            border-radius: 12px;
            overflow: hidden;
        }}
        hr {{
            border-color: {C['border']} !important;
            margin: 1.5rem 0 !important;
        }}
        /* Custom components */
        .hero-title {{
            font-family: 'Instrument Serif', Georgia, serif;
            font-size: 2.6rem;
            font-weight: 400;
            color: {C['ink']};
            line-height: 1.15;
            margin: 0 0 0.5rem 0;
            letter-spacing: -0.02em;
        }}
        .hero-sub {{
            font-size: 1.05rem;
            color: {C['muted']};
            margin: 0 0 1.5rem 0;
            font-weight: 400;
        }}
        .eyebrow {{
            font-size: 0.72rem;
            font-weight: 600;
            letter-spacing: 0.1em;
            text-transform: uppercase;
            color: {C['warm']};
            margin-bottom: 0.6rem;
        }}
        .module-title {{
            font-family: 'Instrument Serif', Georgia, serif;
            font-size: 2rem;
            font-weight: 400;
            color: {C['ink']};
            margin: 0 0 0.25rem 0;
            letter-spacing: -0.01em;
        }}
        .module-meta {{
            font-size: 0.82rem;
            color: {C['muted']};
            margin-bottom: 1.25rem;
        }}
        .card {{
            background: {C['surface']};
            border: 1px solid {C['border']};
            border-radius: 14px;
            padding: 1.25rem 1.4rem;
            margin-bottom: 0.85rem;
            box-shadow: {C['shadow']};
        }}
        .info-panel {{
            background: {C['accent_light']};
            border: 1px solid #C5D9CE;
            border-radius: 12px;
            padding: 1.1rem 1.3rem;
            margin-bottom: 1.25rem;
            font-size: 0.84rem;
            color: {C['ink_soft']};
            line-height: 1.65;
        }}
        .info-panel strong {{
            color: {C['accent']};
            font-weight: 600;
        }}
        .tag {{
            display: inline-block;
            background: {C['surface_alt']};
            color: {C['ink_soft']};
            font-size: 0.72rem;
            font-weight: 500;
            padding: 3px 10px;
            border-radius: 100px;
            margin: 2px 4px 2px 0;
            border: 1px solid {C['border']};
        }}
        .team-card {{
            background: {C['surface']};
            border: 1px solid {C['border']};
            border-radius: 14px;
            padding: 1.4rem;
            box-shadow: {C['shadow']};
            height: 100%;
        }}
        .team-avatar {{
            width: 44px; height: 44px;
            border-radius: 10px;
            display: flex; align-items: center; justify-content: center;
            font-weight: 700; font-size: 0.85rem;
        }}
        .syllabus-card {{
            background: {C['surface']};
            border: 1px solid {C['border']};
            border-radius: 14px;
            padding: 1.2rem 1.3rem;
            box-shadow: {C['shadow']};
            height: 100%;
            transition: border-color 0.15s;
        }}
        .syllabus-card:hover {{
            border-color: {C['accent']};
        }}
        .metric-card {{
            background: {C['surface']};
            border: 1px solid {C['border']};
            border-radius: 12px;
            padding: 1rem;
            text-align: center;
            box-shadow: {C['shadow']};
        }}
        .metric-card.best {{
            border-color: {C['accent']};
            background: {C['accent_light']};
        }}
        .metric-value {{
            font-size: 1.75rem;
            font-weight: 700;
            color: {C['ink']};
            line-height: 1.2;
        }}
        .cluster-card {{
            background: {C['surface']};
            border: 1px solid {C['border']};
            border-left: 3px solid {C['accent']};
            border-radius: 10px;
            padding: 1rem 1.1rem;
            margin-bottom: 0.65rem;
        }}
        .sidebar-brand {{
            padding: 0.25rem 0 1.5rem 0;
            border-bottom: 1px solid {C['border']};
            margin-bottom: 1.25rem;
        }}
        .sidebar-brand h2 {{
            font-family: 'Instrument Serif', Georgia, serif !important;
            font-size: 1.35rem !important;
            font-weight: 400 !important;
            color: {C['ink']} !important;
            margin: 0 !important;
        }}
        .sidebar-brand p {{
            font-size: 0.78rem;
            color: {C['muted']};
            margin: 0.2rem 0 0 0;
        }}
        .pipeline-box {{
            background: {C['surface']};
            border: 1px solid {C['border']};
            border-radius: 12px;
            padding: 1.25rem;
            font-family: 'DM Sans', monospace;
            font-size: 0.8rem;
            color: {C['ink_soft']};
            line-height: 1.7;
            white-space: pre;
        }}
    </style>
    """, unsafe_allow_html=True)


def sidebar_brand():
    st.markdown("""
    <div class="sidebar-brand">
        <p class="eyebrow" style="margin-bottom:0.4rem;">Pakistan Stock Exchange</p>
        <h2>PSX Analytics</h2>
        <p>CS-401 Capstone · Spring 2026</p>
    </div>
    """, unsafe_allow_html=True)


def hero(title: str, subtitle: str, eyebrow: str = "Intelligent Stock Analysis"):
    st.markdown(f"""
    <p class="eyebrow">{eyebrow}</p>
    <h1 class="hero-title">{title}</h1>
    <p class="hero-sub">{subtitle}</p>
    """, unsafe_allow_html=True)


def module_header(title: str, module_key: str, module_info: dict):
    info = module_info.get(module_key, {})
    author = info.get("author", "")
    st.markdown(f"""
    <h2 class="module-title">{title}</h2>
    <p class="module-meta">{author}</p>
    """, unsafe_allow_html=True)


def module_info_box(module_key: str, module_info: dict):
    info = module_info.get(module_key, {})
    if not info:
        return
    tags = "".join(f'<span class="tag">{t.strip()}</span>' for t in info.get("tech", "").split(","))
    st.markdown(f"""
    <div class="info-panel">
        <strong>Source files</strong> — {info.get('files', '')}<br><br>
        <strong>Stack</strong> {tags}<br><br>
        <strong>Purpose</strong> — {info.get('purpose', '')}<br>
        <strong>Rationale</strong> — {info.get('reason', '')}
    </div>
    """, unsafe_allow_html=True)


def style_axes(ax, title="", fig=None):
    ax.set_facecolor(CHART["bg"])
    if fig is not None:
        fig.patch.set_facecolor(CHART["bg"])
    ax.tick_params(colors=CHART["text"], labelsize=9)
    ax.xaxis.label.set_color(CHART["text"])
    ax.yaxis.label.set_color(CHART["text"])
    ax.grid(True, color=CHART["grid"], linewidth=0.8, alpha=0.9)
    ax.set_axisbelow(True)
    for spine in ax.spines.values():
        spine.set_color(CHART["grid"])
        spine.set_linewidth(0.8)
    if title:
        ax.set_title(title, color=CHART["text"], fontweight="600", fontsize=11, pad=12)


def team_card(name: str, sid: str, role: str, files: str, modules: str, accent: str, accent_bg: str, initials: str):
    return f"""
    <div class="team-card">
        <div style="display:flex;align-items:center;gap:12px;margin-bottom:12px;">
            <div class="team-avatar" style="background:{accent_bg};color:{accent};">{initials}</div>
            <div>
                <div style="font-weight:600;font-size:1rem;color:{C['ink']};">{name}</div>
                <div style="font-size:0.8rem;color:{C['muted']};">{sid} · {role}</div>
            </div>
        </div>
        <p style="font-size:0.84rem;color:{C['ink_soft']};margin:0;line-height:1.6;">
            <strong style="color:{C['ink']};">Files</strong> {files}<br>
            <strong style="color:{C['ink']};">Modules</strong> {modules}
        </p>
    </div>
    """
