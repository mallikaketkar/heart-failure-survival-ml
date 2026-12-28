# EECS E6690 — Quick Team Guide

## Start here
1. Unzip this bundle. Open the exports folder.
2. Start model development with clinical11_train_raw.csv.
3. Compare with top2_train_raw.csv, which contains the same patients and only two features.
4. Keep the test files for the final comparison after the team has chosen its models.

## Who does what?
- Member 1 — Paper reproduction: run selected models from the paper with both feature sets. Hand in runnable code, a results table, and notes on differences from the paper.
- Member 2 — New methods: try L1/L2 logistic regression or another agreed method. Choose settings using training cross-validation. Hand in runnable code, chosen settings, and a cross-validation table.
- Member 3 — Final evaluation: collect the final model choices, evaluate them on the shared test set, and make one final comparison table and plots. Everyone helps discuss the findings.

## Which files do I need?
- clinical11_train_raw.csv / clinical11_test_raw.csv: 11 clinical features.
- top2_train_raw.csv / top2_test_raw.csv: serum_creatinine and ejection_fraction only.
- split_manifest.csv: shared train/test assignments and training validation-fold numbers. Match rows by record_id, not by row order. Test rows have no validation-fold number.
- preprocessing.py: use make_preprocessor inside a sklearn Pipeline together with your model. This keeps missing-value filling and scaling inside each training fold.
- *_train_fitted_preprocessor.joblib: already fitted on the entire training set. Use only for final holdout work; do not cross-validate data transformed with these files.
- survival_train.csv / survival_test.csv: optional survival-analysis data. time is the duration and DEATH_EVENT is the event indicator; neither belongs in the covariate list.
- manifest.json: source, seed, package versions, feature order, and limitations.
- requirements-actual.txt: package versions used for this run.
- checksums.json: file checksums for checking copies. Joblib bytes may differ across software versions.
- raw/: the original downloaded CSV.

## Rules for everyone
- Read a CSV with pd.read_csv(path, index_col='record_id').
- DEATH_EVENT is the target: separate it from the inputs. record_id is a row label, not a model feature.
- Do not add time to the classification models.
- Use the same training folds for fair model comparisons. A fold is a small part of the training data temporarily held out to check the model.
- Fit preprocessing, feature selection, and any resampling inside each training fold.
- Choose models, settings, and decision thresholds using training data only.
- Evaluate the test set after those choices are final. Do not revise a model to improve its test score.
- Load joblib files only from trusted sources and use the recorded sklearn version.

## What Members 1 and 2 should send Member 3
Runnable model code, feature set (clinical11 or top2), chosen settings, and training cross-validation results. Member 3 runs the agreed models and reports the final test results consistently.

## What is already finished?
This notebook downloads and checks the data, makes training-data plots, fixes shared splits, builds preprocessing, and exports the files. The example logistic regression checks the workflow only. Final test-set model comparison is not yet done.

Dataset: UCI DOI 10.24432/C5Z89R, CC BY 4.0.
Reference: Chicco & Jurman (2020), DOI 10.1186/s12911-020-1023-5.
