# PSX Intelligent Stock Analysis and Prediction System

CS-401 Artificial Intelligence Capstone Project — Pakistan Stock Exchange (PSX) analysis dashboard built with Python and Streamlit.

**Taha Anwar (24K-3033) Lead Developer** · **Hamza Atif (24K-0594) Co-Developer** — Equal 50% / 50%

## Features

| Module | Description | Author | Source File(s) |
|--------|-------------|--------|----------------|
| EDA Analytics | Interpolation, IQR outliers, correlation matrix | Both | `data/psx_data.py` |
| Supervised ML | DT, RF, Logistic Regression, Naive Bayes | Hamza Atif (24K-0594) | `models/supervised.py` |
| K-Means Clustering | Stock segmentation by Return vs P/E | Taha Anwar (24K-3033) | `models/clustering.py` |
| Bayesian Networks | Exact belief propagation with CPTs | Hamza Atif (24K-0594) | `models/bayesian.py` |
| CSP Optimizer | DFS backtracking portfolio allocation | Taha Anwar (24K-3033) | `models/csp.py` |
| Academia & Exporters | Report, slides, viva Q&A prep | Hamza Atif (24K-0594) | `data/deliverables.py` |

## Prerequisites

- Python 3.10 or higher
- pip

## Run Locally

**First, install dependencies:**
```bash
pip install -r requirements.txt
```

**Then start the dashboard — any ONE of these methods:**

| Method | Command |
|--------|---------|
| Recommended | `streamlit run app.py` |
| Click Run on `app.py` | `python app.py` (auto-starts Streamlit) |
| Launcher script | `python run.py` |
| Windows double-click | `run.bat` |
| Cursor / VS Code | Press **F5** → choose **"PSX Dashboard (Streamlit)"** |

The dashboard opens at **http://localhost:8501**

> **Note:** Do NOT expect a window when running `python app.py` directly in bare mode.
> The app is a **web dashboard** — it always opens in your browser via Streamlit.

## Project Structure

```
├── app.py                  # Main Streamlit dashboard
├── requirements.txt        # Python dependencies
├── data/
│   ├── psx_data.py         # PSX stock data & EDA utilities
│   └── deliverables.py     # Syllabus, viva Q&A, slides
└── models/
    ├── supervised.py       # ML classifiers
    ├── clustering.py       # K-Means algorithm
    ├── bayesian.py         # Bayesian belief network
    └── csp.py              # CSP portfolio solver
```

## Dependencies

- **streamlit** — Web dashboard UI
- **pandas / numpy** — Data processing
- **matplotlib / seaborn** — Charts and heatmaps
- **scikit-learn** — (available for extended use)
