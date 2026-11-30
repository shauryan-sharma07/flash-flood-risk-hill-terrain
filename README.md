# Flash-Flood Risk Assessment for Hill Terrain (Supervised Learning)

A complete, end-to-end **supervised machine learning** system for assessing **flash-flood risk levels** (`Low`, `Moderate`, `High`, `Severe`) and estimating **peak runoff discharge ($\text{m}^3/\text{s}$)** across steep hill-terrain catchments.

## Highlights

- **Physics-Informed Hill-Terrain Dataset (`src/data_generator.py`)**: 3,600 hydrometeorological events modeled across 12 hill basins with monsoon/cloudburst rainfall regimes, slope angle, Topographic Wetness Index (TWI), NDVI vegetation index, soil permeability, lithology, land cover, stream stage, and realistic sensor missingness (~2.5%).
- **Leakage-Free Feature & Preprocessing Pipeline (`src/features.py`)**: Custom `HillHydrologyFeatureEngineer` (`intensity_persistence_ratio`, `saturation_excess_index`, `hillslope_runoff_potential`, `effective_rainfall_mm`, `flashiness_index`) composed inside a `scikit-learn` `ColumnTransformer` (`SimpleImputer`, `StandardScaler`, `OneHotEncoder`).
- **Multi-Model Benchmarking & Hyperparameter Tuning (`src/train.py`)**:
  - 5-fold `StratifiedKFold` cross-validation across 5 supervised classifiers: `LogisticRegression`, `DecisionTree`, `RandomForest`, `HistGradientBoosting`, and `MLPClassifier`.
  - `RandomizedSearchCV` tuning on top ensemble models optimizing `f1_macro`.
  - Companion supervised regression (`HistGradientBoostingRegressor` vs `RandomForestRegressor`) predicting `peak_discharge_m3s`.
- **Evaluation & Diagnostics (`src/evaluate.py`)**: Generates 6 evaluation figures in `reports/figures/` (EDA distributions, CV vs. Test benchmark, confusion matrix, OvR ROC curves, permutation feature importance, and regression fit).
- **CLI & FastAPI Interactive Dashboard (`src/predict.py`, `app/main.py`)**: Single-event prediction with top contributing factors, batch CSV scoring, and a live web dashboard.

## Quickstart

```bash
# 1. Run end-to-end training, tuning, and evaluation plot generation
python run_pipeline.py --regenerate

# 2. Run single-sample CLI prediction
python -m src.predict --rainfall-1h 95 --slope 39 --soil-moisture 0.84 --land-cover "Barren/Rocky"

# 3. Run unit & API integration tests
python -m unittest discover -s tests -v

# 4. Launch the interactive web dashboard (runs on port 8080)
python run_server.py
# or: uvicorn app.main:app --host 127.0.0.1 --port 8080 --reload
```
Open `http://127.0.0.1:8080` in your browser to interact with the live predictor, model benchmark charts, and batch CSV scorer.
