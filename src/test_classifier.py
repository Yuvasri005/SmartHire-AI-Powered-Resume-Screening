import sys
from pathlib import Path

# Add project root to sys.path
PROJECT_ROOT = Path(__file__).resolve().parent.parent
if str(PROJECT_ROOT) not in sys.path:
    sys.path.append(str(PROJECT_ROOT))

from src.models.classifier import predict_category

resume = """
Python
Machine Learning
SQL
Data Analysis
Pandas
NumPy
Scikit-learn
"""

result = predict_category(resume)

print("Predicted Category:", result)