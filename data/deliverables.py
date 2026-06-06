"""Academic deliverables: syllabus topics, viva Q&A, and copilot answers."""

TEAM = {
    "taha": {"name": "Taha Anwar", "id": "24K-3033", "role": "Lead Developer"},
    "hamza": {"name": "Hamza Atif", "id": "24K-0594", "role": "Co-Developer"},
}

FILE_OWNERSHIP = [
    {"file": "app.py", "author": "Both", "share": "Taha: Home/EDA/K-Means/CSP UI  |  Hamza: Supervised/Bayesian/Academia UI"},
    {"file": "data/psx_data.py", "author": "Both", "share": "Taha: dataset, outliers, stats  |  Hamza: interpolation & forward-fill"},
    {"file": "data/deliverables.py", "author": "Hamza Atif", "share": "Syllabus, viva Q&A, slides, co-pilot content"},
    {"file": "models/supervised.py", "author": "Hamza Atif", "share": "Decision Tree, Random Forest, Logistic Regression, Naive Bayes"},
    {"file": "models/clustering.py", "author": "Taha Anwar", "share": "K-Means clustering with centroid convergence"},
    {"file": "models/bayesian.py", "author": "Hamza Atif", "share": "Bayesian belief network exact inference"},
    {"file": "models/csp.py", "author": "Taha Anwar", "share": "DFS backtracking portfolio CSP solver"},
    {"file": "requirements.txt", "author": "Hamza Atif", "share": "Python dependency pinning"},
    {"file": "README.md", "author": "Taha Anwar", "share": "Project setup and structure documentation"},
]

MODULE_INFO = {
    "home": {
        "author": "Both",
        "files": "app.py, data/deliverables.py",
        "tech": "Streamlit, Custom CSS",
        "purpose": "Landing dashboard with syllabus overview, team info, pipeline diagram, and AI co-pilot Q&A.",
        "reason": "Provides a single entry point so evaluators can navigate all five AI modules from one interface.",
    },
    "eda": {
        "author": "Both (Taha: charts/stats  |  Hamza: imputation)",
        "files": "data/psx_data.py, app.py (EDA tab)",
        "tech": "Linear Interpolation, Forward Fill, IQR, SMA, Matplotlib, Seaborn",
        "purpose": "Cleans missing stock prices, flags outlier spikes, and visualizes price/volume trends with correlation analysis.",
        "reason": "Financial data often has gaps and anomalies; preprocessing ensures downstream ML models train on reliable inputs.",
    },
    "supervised": {
        "author": "Hamza Atif (24K-0594)",
        "files": "models/supervised.py, app.py (Supervised tab)",
        "tech": "Decision Tree, Random Forest, Logistic Regression, Naive Bayes (from scratch)",
        "purpose": "Trains four classifiers to predict next-day stock direction (Up/Down) or recommendation (Buy/Hold/Sell) and compares their accuracy.",
        "reason": "Comparing classifier families is a core CS-401 objective — shows trade-offs between parametric and ensemble models.",
    },
    "unsupervised": {
        "author": "Taha Anwar (24K-3033)",
        "files": "models/clustering.py, app.py (K-Means tab)",
        "tech": "K-Means, Squared Euclidean Distance, Matplotlib scatter plots",
        "purpose": "Groups PSX stocks into risk-return segments using Expected Return % and P/E Ratio without predefined labels.",
        "reason": "Unsupervised clustering reveals natural market groupings useful for diversification and asset screening.",
    },
    "bayesian": {
        "author": "Hamza Atif (24K-0594)",
        "files": "models/bayesian.py, app.py (Bayesian tab)",
        "tech": "Bayesian DAG, CPTs, Exact Variable Elimination",
        "purpose": "Computes P(High Performance) given evidence on market trend, volume, and dividend history.",
        "reason": "Bayesian networks provide interpretable probabilistic reasoning — explaining WHY a stock may perform well under uncertainty.",
    },
    "csp": {
        "author": "Taha Anwar (24K-3033)",
        "files": "models/csp.py, app.py (CSP tab)",
        "tech": "DFS Backtracking, Forward Constraint Checking",
        "purpose": "Finds valid portfolio weight allocations satisfying budget, risk, sector, and return constraints.",
        "reason": "CSP is a classical AI search technique demonstrating combinatorial optimization for real investment problems.",
    },
    "academia": {
        "author": "Hamza Atif (24K-0594)",
        "files": "data/deliverables.py, app.py (Academia tab)",
        "tech": "Streamlit tabs, static content data",
        "purpose": "In-app project report, defense slides navigator, and viva Q&A preparation.",
        "reason": "Supports capstone defense directly from the running application without external documents.",
    },
}

SYLLABUS_TOPICS = [
    {
        "moduleName": "Exploratory Data Analysis",
        "topicTitle": "Data Preprocessing & Descriptive Statistics",
        "algorithmName": "Linear Interpolation & Interquartile Range (IQR)",
        "explanation": (
            "Demonstrates data cleaning, handling missing observations through linear interpolation, "
            "and outlier identification via IQR thresholds (Q1 - 1.5*IQR to Q3 + 1.5*IQR). "
            "Essential phase for cleaning noisy financial market data before feed-forward modeling."
        ),
    },
    {
        "moduleName": "Supervised Learning",
        "topicTitle": "Classification Algorithms & Hypothesis Testing",
        "algorithmName": "Decision Trees, Random Forests, Logistic Regression, and Naive Bayes",
        "explanation": (
            "Models conditional probabilities of stock directional adjustments (Up/Down) and strategic "
            "classifications (Buy, Sell, Hold). Contrasts parametric and non-parametric ensemble "
            "bootstrap decision boundaries (Random Forest)."
        ),
    },
    {
        "moduleName": "Unsupervised Learning",
        "topicTitle": "Clustering & Pattern Recognition",
        "algorithmName": "K-Means Clustering",
        "explanation": (
            "Applies cluster grouping to segment asset catalogs based on P/E ratios and expected return "
            "percentages. Uses geometric centroid walks to classify stocks without explicit labels."
        ),
    },
    {
        "moduleName": "Bayesian Networks",
        "topicTitle": "Probabilistic Graphical Models (PGMs) & Belief Networks",
        "algorithmName": "Exact Inference via Joint State Summation",
        "explanation": (
            "Configures a Directed Acyclic Graph (DAG) charting conditional dependency arcs between "
            "macro trends, trading volume, dividend history, and performance indicators."
        ),
    },
    {
        "moduleName": "CSP Portfolio Optimizer",
        "topicTitle": "Constraint Satisfaction Problems",
        "algorithmName": "Backtracking Search with Forward Checking",
        "explanation": (
            "Defines stock selection as variables and weight assignments as discrete domains. "
            "Evaluates constraints via recursive depth-first backtracking to locate valid allocations."
        ),
    },
]

VIVA_QUESTIONS = [
    {
        "topic": "Supervised Learning",
        "question": 'What is the "Naive" assumption in the Naive Bayes of your stock prediction model?',
        "answer": (
            "The naive assumption is that all predictor features (e.g. SMA trend, volume spike, momentum) "
            "are completely independent of one another given the class label."
        ),
    },
    {
        "topic": "Supervised Learning",
        "question": "How does a Random Forest improve upon a single Decision Tree?",
        "answer": (
            "Random Forest employs Bagging to train multiple independent trees on random subsets of data, "
            "achieving superior generalization by voting."
        ),
    },
    {
        "topic": "Unsupervised Learning",
        "question": "How do you determine the optimal value of K in K-Means clustering?",
        "answer": (
            "The optimal K is typically determined using the Elbow Method or Silhouette Score. "
            "In this analyzer, K ranges from 2 to 5."
        ),
    },
    {
        "topic": "Bayesian Network",
        "question": "What is a Conditional Probability Table (CPT)?",
        "answer": (
            "A CPT specifies the probability distribution of a node given each possible combination "
            "of its parent states."
        ),
    },
    {
        "topic": "CSP Solver",
        "question": "What are the main elements of your CSP formulation of portfolio optimizer?",
        "answer": (
            "Variables: Selected stocks. Domains: Permitted discrete weights (0% to 80% in 10% steps). "
            "Constraints: Sum equals 100%, cost <= budget, risk <= ceiling, return >= minimum."
        ),
    },
    {
        "topic": "EDA",
        "question": "Why do we need to detect and clean outliers in stock performance data?",
        "answer": (
            "Outliers can distort parameter estimation and shift decision boundaries of classifiers."
        ),
    },
]

COPILOT_ANSWERS = {
    "team": (
        "Equal 50/50 division: Taha Anwar (24K-3033, Lead Dev) owns app shell, psx_data.py, "
        "clustering.py, csp.py, and README. Hamza Atif (24K-0594, Co-Dev) owns supervised.py, "
        "bayesian.py, deliverables.py, and requirements.txt. Both co-authored EDA imputation/outliers."
    ),
    "supervised": (
        "Hamza Atif implemented 4 supervised models (Decision Trees, Random Forests, "
        "Logistic Regressions, and Naive Bayes). Random Forest achieved the highest average "
        "accuracy (72%-76%) because ensemble voting prunes noise better than single trees."
    ),
    "unsupervised": (
        "Taha Anwar coded the K-Means clustering algorithm. By computing iterative Euclidean "
        "distance centroids between Returns and P/E ratios, stocks are grouped into defensive "
        "dividend payors, high-growth stocks, or speculative plays."
    ),
    "bayesian": (
        "Hamza Atif formulated the Bayesian DAG for Module 4. We map Market Trend to Trading "
        "Volume and Performance. Exact state summation computes posterior probability of high "
        "performance given evidence."
    ),
    "csp": (
        "Taha Anwar formulated the CSP for Module 5. Using recursive depth-first backtracking "
        "with forward branch checking, the system prunes assets exceeding budget or risk limits."
    ),
}

SLIDES_DATA = [
    {
        "title": "PSX Intelligent Stock Analysis & Prediction System",
        "sub": "CS Undergraduate Capstone AI Course Project Presentation",
        "bullets": [
            "Taha Anwar (24K-3033, Lead Dev) & Hamza Atif (24K-0594, Co-Dev)",
            "Project Goal: Modeling Pakistani stock behaviors using unified AI paradigms",
            "Frameworks: Cleansing, Classification, Clustering, PGMs, and CSP",
        ],
    },
    {
        "title": "Exploratory Data Analysis & Preprocessing",
        "sub": "Module 01: Preprocessing & Outlier Stage",
        "bullets": [
            "Data Source: PSX stock vectors (HUBC, OGDC, SYS, etc.)",
            "Missing Data: Linear Interpolation resolving index gaps",
            "Outlier Mitigation: Interquartile Range boundary clipping",
        ],
    },
    {
        "title": "Supervised Learning Movement Prediction",
        "sub": "Module 02: Classic ML Classification Algorithms",
        "bullets": [
            "Models: Decision Trees, Random Forests, Logistic Regression, Naive Bayes",
            "Targets: next-day direction (Up/Down) & Buy/Sell/Hold recommendations",
            "Winner: Random Forest (72%-76% accuracy on PSX validations)",
        ],
    },
    {
        "title": "Unsupervised K-Means Clustering",
        "sub": "Module 03: Categorizing risk-return stock profiles",
        "bullets": [
            "Variables: Expected Return % & Price-to-Earnings ratios",
            "Centroid walks: Iterative Euclidean clustering optimization",
            "Segments: Dividend funds, Growth stocks, Underpriced bargains",
        ],
    },
    {
        "title": "Bayesian PGMs & Belief Networks",
        "sub": "Module 04: Probabilistic Graphical Influence maps",
        "bullets": [
            "DAG: Market Trend -> Volume; Dividend -> Performance",
            "Inference: Exact Joint Variable Elimination",
            "Result: Dynamic posterior probability propagation",
        ],
    },
    {
        "title": "CSP Backtrack Portfolio Optimizer",
        "sub": "Module 05: Solving allocation models with constraint checks",
        "bullets": [
            "Variables: Budget fractions allocated to selected stocks",
            "Constraints: Sector scopes, volatility ceiling, return targets",
            "Engine: Recursive DFS backtracking with forward-checks",
        ],
    },
    {
        "title": "Conclusion & Project Defense",
        "sub": "Project recap dashboard",
        "bullets": [
            "Python exports verified with Pandas, Matplotlib, Streamlit, Scikit-Learn",
            "Defense: High ratings on graphical representation & backtracked tracer logs",
        ],
    },
]
