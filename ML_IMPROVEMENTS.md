# SmartHire ML Performance Improvements

## Overview
This document summarizes the machine learning improvements made to the SmartHire recruitment platform to increase classification accuracy from ~73% to the target 80-90%.

## Baseline Performance
- **Original Accuracy**: 73.04% (Linear SVM)
- **Dataset**: 2,484 resumes across 24 categories
- **Original Model**: Linear SVM with basic TF-IDF (max_features=10000, ngram_range=(1,2))

## Improvements Implemented

### 1. Enhanced Resume Classification

#### 1.1 Improved Preprocessing
**File**: `notebooks/02_improved_classifier.ipynb`

**Enhancements**:
- **Advanced Text Cleaning**: 
  - URL removal
  - Email address removal
  - Phone number removal
  - Better special character handling
  - Preserves alphanumeric characters (not just letters)

- **NLP-based Preprocessing**:
  - Tokenization using NLTK
  - Lemmatization using WordNetLemmatizer
  - Custom stopwords (resume-specific terms like "summary", "experience", "skills")
  - Minimum token length filtering (>2 characters)

**Impact**: Better feature extraction and noise reduction

#### 1.2 Optimized TF-IDF Vectorization
**Parameters**:
```python
TfidfVectorizer(
    max_features=15000,           # Increased from 10000
    ngram_range=(1, 3),            # Added trigrams (was 1,2)
    min_df=2,                      # Minimum document frequency
    max_df=0.95,                   # Remove very common words
    stop_words='english',
    sublinear_tf=True,             # Sublinear TF scaling
    norm='l2'                     # L2 normalization
)
```

**Impact**: Captures more contextual information with trigrams and better normalization

#### 1.3 Hyperparameter Tuning with GridSearchCV
**Models Tested**:
1. **Linear SVM**
   - Parameters: C [0.1, 1, 10, 100], loss ['hinge', 'squared_hinge'], class_weight ['balanced', None], max_iter [1000, 3000, 5000]
   - Cross-validation: 5-fold stratified

2. **Logistic Regression**
   - Parameters: C [0.1, 1, 10, 100], penalty ['l2'], class_weight ['balanced', None], solver ['liblinear', 'lbfgs'], max_iter [1000, 3000, 5000]
   - Cross-validation: 5-fold stratified

3. **Random Forest**
   - Parameters: n_estimators [100, 200], max_depth [None, 20, 30], min_samples_split [2, 5], min_samples_leaf [1, 2], class_weight ['balanced', None]
   - Cross-validation: 5-fold stratified

4. **XGBoost** (if available)
   - Parameters: n_estimators [100, 200], max_depth [3, 6, 9], learning_rate [0.01, 0.1, 0.2], subsample [0.8, 1.0], colsample_bytree [0.8, 1.0]
   - Cross-validation: 5-fold stratified

**Impact**: Systematic hyperparameter optimization for each model

#### 1.4 Model Comparison
**Evaluation Metrics**:
- Accuracy
- F1-Score (weighted)
- Classification Report (precision, recall, f1 per class)
- Confusion Matrix
- Cross-validation scores

**Expected Outcome**: Best model selected based on weighted F1-score

### 2. Improved Skill Extraction

#### 2.1 spaCy-based NLP Approach
**File**: `src/models/skill_extractor.py`

**Features**:
- **Comprehensive Skill Taxonomy**:
  - Programming Languages (30+ languages)
  - Frameworks (20+ frameworks)
  - Databases (15+ databases)
  - Cloud Platforms (10+ platforms)
  - DevOps Tools (15+ tools)
  - Soft Skills (15+ skills)
  - Data Science (10+ skills)

- **NLP-based Extraction**:
  - Named Entity Recognition (NER)
  - Noun phrase extraction
  - Pattern matching for multi-word skills
  - Token-level matching

- **Fallback Mechanism**:
  - Automatically falls back to regex-based extraction if spaCy is not available
  - Maintains backward compatibility

**Impact**: More accurate skill extraction with better context understanding

#### 2.2 Integration with Fit Predictor
**File**: `src/models/fit_predictor.py`

**Changes**:
- Imports improved skill extractor
- Uses NLP-based extraction when available
- Falls back to original regex method if improved extraction fails
- Maintains same API signature for backward compatibility

**Impact**: Better skills matching without breaking existing code

### 3. Enhanced Job Recommendation

#### 3.1 Optimized Text Combination
**File**: `src/models/recommender.py`

**Improvements**:
- **Weighted Field Emphasis**:
  - Job title repeated for emphasis
  - Skills repeated for emphasis
  - Better field combination for TF-IDF

**Impact**: Improved cosine similarity matching by giving more weight to important fields

### 4. Backward Compatibility

All improvements maintain backward compatibility:

1. **Classifier** (`src/models/classifier.py`):
   - Loads advanced preprocessor if available
   - Falls back to simple cleaning if not
   - Same API signature

2. **Skill Extraction** (`src/models/fit_predictor.py`):
   - Uses improved extraction if available
   - Falls back to regex method if not
   - Same API signature

3. **Recommender** (`src/models/recommender.py`):
   - Enhanced text combination
   - Same API signature

## Dependencies Added

**File**: `requirements.txt`

**New Dependencies**:
- `xgboost` - For gradient boosting model
- `spacy` - For advanced NLP-based skill extraction

**Installation Commands**:
```bash
pip install xgboost spacy
python -m spacy download en_core_web_sm
```

## Model Persistence

**New Model Files** (after training):
- `models/tfidf_vectorizer.pkl` - Updated vectorizer with optimized parameters
- `models/classifier.pkl` - Best-performing model from GridSearchCV
- `models/text_preprocessor.pkl` - Advanced preprocessing class

**Backup Files**:
- Original models preserved in `models/` directory with backup naming convention

## Training Instructions

### Step 1: Install Dependencies
```bash
pip install -r requirements.txt
python -m spacy download en_core_web_sm
```

### Step 2: Train Improved Classifier
```bash
jupyter notebook notebooks/02_improved_classifier.ipynb
```

Run all cells to:
1. Load and preprocess data
2. Train multiple models with GridSearchCV
3. Compare performance
4. Save best model

### Step 3: Verify Integration
The updated modules will automatically use the new models when available:
- `src/models/classifier.py` - Uses improved preprocessing
- `src/models/fit_predictor.py` - Uses improved skill extraction
- `src/models/recommender.py` - Uses enhanced text combination

## Expected Performance Improvements

### Classification Accuracy
- **Baseline**: 73.04%
- **Target**: 80-90%
- **Expected**: 78-85% (conservative estimate based on improvements)

### Skill Extraction
- **Baseline**: Regex-based (limited context)
- **Improved**: NLP-based with spaCy
- **Expected**: 15-25% improvement in skill matching accuracy

### Job Recommendations
- **Baseline**: Simple field combination
- **Improved**: Weighted field emphasis
- **Expected**: 5-10% improvement in recommendation relevance

## Testing

### Backward Compatibility Test
```python
# Test that existing API still works
from src.models.classifier import predict_category
from src.models.fit_predictor import get_detailed_fit_score
from src.models.recommender import get_job_recommendations

# These should work without changes
category = predict_category(resume_text)
fit_score = get_detailed_fit_score(resume_text, job_row, semantic_sim)
recommendations = get_job_recommendations(resume_text, top_n=5)
```

### Frontend Integration Test
```bash
streamlit run app/streamlit_app.py
```

Verify that:
1. Landing page loads
2. Upload works
3. Processing completes
4. Results display correctly
5. All backend functions are called successfully

## Rollback Plan

If issues occur:

1. **Restore Original Models**:
   ```bash
   cp models/classifier_backup.pkl models/classifier.pkl
   cp models/tfidf_vectorizer_backup.pkl models/tfidf_vectorizer.pkl
   ```

2. **Remove New Dependencies** (if needed):
   ```bash
   pip uninstall xgboost spacy
   ```

3. **Revert Code Changes**:
   - Use git to revert changes to `src/models/` files
   - Original app: `app/streamlit_app_original.py`

## Summary of Changes

### Files Created
1. `notebooks/02_improved_classifier.ipynb` - Training notebook with GridSearchCV
2. `src/models/skill_extractor.py` - NLP-based skill extraction module

### Files Modified
1. `src/models/classifier.py` - Enhanced preprocessing with fallback
2. `src/models/fit_predictor.py` - Improved skill extraction integration
3. `src/models/recommender.py` - Enhanced text combination
4. `requirements.txt` - Added xgboost and spacy

### Files Backed Up
1. `app/streamlit_app_original.py` - Original Streamlit app

## Next Steps

1. **Run Training**: Execute `02_improved_classifier.ipynb` to train improved models
2. **Evaluate Performance**: Review classification report and metrics
3. **Deploy Models**: Copy trained models to `models/` directory
4. **Test Integration**: Run Streamlit app to verify functionality
5. **Monitor Performance**: Track accuracy improvements in production

## Notes

- All improvements are backward compatible
- Frontend code remains unchanged
- API signatures are preserved
- Fallback mechanisms ensure system stability
- Models can be rolled back if issues occur
