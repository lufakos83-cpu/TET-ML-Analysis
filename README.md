# TET-ML-Analysis

Machine learning analysis of immunohistochemistry (IHC) H-score biomarkers for predicting
**Masaoka-Koga stage** and **WHO histological risk group** in thymic epithelial tumors (TETs),
a rare cancer where datasets are small. The code accompanies a peer-reviewed article published in *Diagnostics* (2026) and
focuses on honest evaluation with limited data: no information from the test split is used
for feature selection, oversampling or model fitting.

## Associated publication

Kitrou K, Mandrakis G, Tsirogiannis G, Theocharis S, Halkiopoulos C, Stamatiou Y.
"Machine Learning-Based Prediction of Masaoka-Koga Stage and WHO Histological Risk Group in
Thymic Epithelial Tumors Using Biomarker Combinations." *Diagnostics* 2026, 16(13), 2118.
Published 7 July 2026. [https://doi.org/10.3390/diagnostics16132118](https://doi.org/10.3390/diagnostics16132118)

## What the pipeline does

- **Biomarkers:** 19 epithelial H-scores (Hippo pathway: YAP, TAZ, TEAD4, LATS1; ephrin
  receptors EphA2, EphA6; HDAC1 to HDAC6; PD-L1 SP263 and SP142), cytoplasmic, nuclear or
  membranous.
- **Endpoints:** binary Masaoka-Koga stage (early I to IIb vs advanced III to IVb) and binary
  WHO risk group (low: A, AB, B1 vs high: B2, B3, thymic carcinoma).
- **Evaluation:** 100 repeated stratified 70/30 train/test splits, with confidence intervals
  across splits for AUC, accuracy, precision, recall (sensitivity), specificity, F1 and
  Brier score.
- **Leakage control (nested selection):** in every split the top-5 markers are ranked on the
  training part only. Their selection frequency across the 100 splits justifies the
  pre-specified marker combinations, which are then evaluated on all splits.
- **Class imbalance:** SMOTE applied to the training part only, with a sensitivity analysis
  without SMOTE.
- **Models:** Logistic Regression and XGBoost, compared at univariate, bivariate, trivariate
  and tetrad level (does a fourth marker add information to the best triad?).
- **Interpretation:** LR coefficients across splits, Spearman correlation of the selected
  markers, ROC curves from one to three markers, H-score distributions by stage and WHO
  subtype, a shallow decision tree as an exploratory visual, and a cross-endpoint test
  (stage model applied to the WHO outcome).

## Repository

| Path | Content |
|---|---|
| `Kitrou_Masaoka_Nested_v5.ipynb` | Masaoka-Koga stage prediction |
| `Kitrou_WHO_Nested_v5.ipynb` | WHO risk group prediction |
| `synthetic/make_synthetic_data.py` | Creates synthetic stand-in data with the same schema |
| `requirements.txt` | Python dependencies |

## Run it

```bash
python -m venv .venv && source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -r requirements.txt
python synthetic/make_synthetic_data.py              # only if you do not have the real data
jupyter notebook
```

Open a notebook and run all cells. Tables are written as CSV files and figures as PNG files
next to the notebook.

## Data

The H-score datasets (`thymomas_with_all_epithelial_Hscores.xlsx` and
`thymomas_WHO_with_subtype.xlsx`) are not publicly available due to institutional data
governance constraints. They are available from the corresponding author upon reasonable
request and subject to ethical approval. Place the Excel files in the same directory as the
notebooks before running.

`synthetic/make_synthetic_data.py` writes files with the same names and columns, filled with
random values and a weak artificial signal. They exist only so the code can be executed and
reviewed. **Results on synthetic data have no clinical meaning and do not reproduce the
paper.**

## Author

Konstantinos Kitrou, PhD candidate, University of Patras: machine learning and predictive
modelling in data-scarce clinical settings.
