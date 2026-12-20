# SmartHire — AI-Powered Resume Screening

SmartHire is a Streamlit-based recruitment portal that parses uploaded resumes, classifies candidates into job categories, extracts skills, predicts candidate-job fit, clusters job domains, and recommends matching job postings with interactive analytics and history tracking.

## Features

- **Multi-format Resume Parsing** (`src/parsing/resume_parser.py`): Extracts text from `.pdf`, `.docx`/`.doc`, and `.txt` files using `PyPDF2` and `python-docx`.
- **Job Category Classification** (`src/models/classifier.py`): Uses a trained TF-IDF vectorizer and Linear SVM model (baseline: 73.04% accuracy across 24 resume categories; see [`ML_IMPROVEMENTS.md`](ML_IMPROVEMENTS.md) for tuning notes and experiments).
- **Skill Extraction** (`src/models/skill_extractor.py`): NLP-based skill extraction with spaCy and a categorized skill taxonomy covering programming languages, frameworks, databases, cloud platforms, DevOps tools, soft skills, and data science.
- **Job Recommendations & Fit Scoring** (`src/models/recommender.py`, `src/models/fit_predictor.py`): Matches resumes against `data/processed/jobs_clean.csv` using weighted TF-IDF cosine similarity along with education, experience, and skill matching heuristics.
- **Job Domain Clustering** (`src/models/clustering.py`): Unsupervised K-Means clustering (`K=8`) over job postings with labeled domains stored in `models/cluster_names.json`.
- **Persistence & History** (`src/data/db.py`): Automatically initializes a local SQLite database (`data/smarthire.db`) with `users`, `resumes`, and `results` tables.
- **Multi-Page Streamlit UI** (`app/streamlit_app.py`): Includes Landing, Upload, Processing, Results, Analytics, Download, History, and Settings pages with a sidebar profile and stats panel.

## Project Structure

```text
smarthire/
├── app/
│   ├── streamlit_app.py         # Main Streamlit entry point
│   ├── sidebar.py               # Sidebar profile, navigation, and stats
│   ├── ui_components.py         # Reusable UI components
│   └── pages/                   # App pages (landing, upload, processing, results,
│                                #   analytics, download, history, settings)
├── src/
│   ├── data/db.py               # SQLite database initialization and queries
│   ├── features/text_features.py# Text cleaning and TF-IDF vectorizer loader
│   ├── models/
│   │   ├── classifier.py        # Resume category classifier
│   │   ├── clustering.py        # K-Means job domain clustering
│   │   ├── fit_predictor.py     # Education/experience/skills fit scoring
│   │   ├── recommender.py       # Cosine-similarity job recommender
│   │   └── skill_extractor.py   # Skill extraction and matching
│   ├── parsing/resume_parser.py # PDF, DOCX, and TXT parser
│   └── test_classifier.py       # Quick classifier test script
├── models/                      # Pre-trained artifacts and cluster labels
├── data/
│   ├── raw/                     # Source resume, job postings, and O*NET datasets
│   ├── processed/jobs_clean.csv # Cleaned jobs corpus used by the recommender
│   └── smarthire.db             # Local SQLite database (auto-initialized)
├── notebooks/
│   ├── 01_eda.ipynb             # Exploratory data analysis
│   └── 02_improved_classifier.ipynb # Preprocessing, TF-IDF & model tuning
├── ML_IMPROVEMENTS.md           # Summary of ML pipeline improvements
├── requirements.txt             # Python dependencies
└── LICENSE                      # Repository license
```

## Setup & Usage

1. **Create and activate a virtual environment**

   ```bash
   python -m venv venv
   # Windows (PowerShell)
   .\venv\Scripts\Activate.ps1
   # macOS / Linux
   source venv/bin/activate
   ```

2. **Install dependencies**

   ```bash
   pip install -r requirements.txt
   ```

   If using spaCy-based skill extraction or NLTK preprocessing notebooks, download the corresponding NLP resources as needed (e.g., `python -m spacy download en_core_web_sm`).

3. **Run the Streamlit app**

   ```bash
   streamlit run app/streamlit_app.py
   ```

4. **Test the classifier module**

   ```bash
   python -m src.test_classifier
   ```

## License

See [`LICENSE`](LICENSE) for details.
