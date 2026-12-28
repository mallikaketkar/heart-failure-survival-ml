from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline
from sklearn.impute import SimpleImputer
from sklearn.preprocessing import StandardScaler
CONTINUOUS = ['age', 'creatinine_phosphokinase', 'ejection_fraction', 'platelets', 'serum_creatinine', 'serum_sodium']
BINARY = ['anaemia', 'diabetes', 'high_blood_pressure', 'sex', 'smoking']
def make_preprocessor(features, scale=True):
    # Select columns explicitly and discard all other fields, including time and IDs.
    continuous = [column for column in features if column in CONTINUOUS]
    binary = [column for column in features if column in BINARY]
    numeric_steps = [("imputer", SimpleImputer(strategy="median"))]
    if scale:
        numeric_steps.append(("scaler", StandardScaler()))
    transformers = [("continuous", Pipeline(numeric_steps), continuous)]
    if binary:
        transformers.append(("binary", SimpleImputer(strategy="most_frequent"), binary))
    return ColumnTransformer(transformers, remainder="drop", verbose_feature_names_out=False)
