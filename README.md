# Predicting Survival in Heart Failure Patients

Final project for EECS E6690 (Topics in Data-Driven Analysis and Computation), Columbia University, Fall 2026.
**Team:** Jocelyn He, Mallika Ketkar, Daniel Nahum

Can two routine hospital measurements, ejection fraction and serum creatinine, predict which heart failure patients are at highest risk? We reproduced the random forest results of Chicco and Jurman (2020) on the UCI Heart Failure Clinical Records dataset (299 patients), then compared them with lasso logistic regression and a generalized additive model (GAM).

## Main findings
- All methods ranked serum creatinine and ejection fraction as the two most important predictors.
- The two-feature random forest and GAM matched or beat their 11-feature versions (two-feature GAM: cross-validated MCC 0.437).
- The methods differ more in interpretability than in accuracy; with 299 patients, the size of the two-feature advantage can't be pinned down precisely.

## Notebooks (run in order, e.g. in Google Colab)
| Notebook | What it does |
|---|---|
| `01_Data_Preparation.ipynb` | Loads the UCI data, exploratory analysis, stratified 239/60 train/test split |
| `02_Section3_reproduction.ipynb` | Random forest reproduction (report Sections 2–3) |
| `03_Section4_lasso_and_ridge.ipynb` | Lasso and ridge logistic regression (Section 4.1) |
| `04_Section4_GAM_and_final_comparison.ipynb` | GAM and final held-out test comparison (Sections 4.2–4.3) |

`data_bundle/` holds the exports from notebook 01: `preprocessing.py`, the 11-feature and 2-feature train/test CSVs, fitted preprocessors, the split manifest and checksums.

## Data
UCI Heart Failure Clinical Records, https://doi.org/10.24432/C5Z89R

## Reference
Chicco, D. and Jurman, G. (2020). Machine learning can predict survival of patients with heart failure from serum creatinine and ejection fraction alone. *BMC Medical Informatics and Decision Making*, 20, 16.
