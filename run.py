"""Launch the PSX Streamlit dashboard. Run this file or use: streamlit run app.py"""

import subprocess
import sys
from pathlib import Path

APP = Path(__file__).parent / "app.py"

if __name__ == "__main__":
    print("\n>>> Starting PSX Dashboard at http://localhost:8501\n")
    subprocess.run([sys.executable, "-m", "streamlit", "run", str(APP)])
