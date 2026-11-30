
# Machine Learning Implementation Patterns

This document contains reusable implementation patterns for data preprocessing, feature engineering, model training, evaluation, and prediction using Pandas and Scikit-learn.

---

# 1. Data Preprocessing

## 1.1 Separate Features and Target

For supervised learning, separate independent features from the target variable.

```python
X = df.drop(columns=["target"])
y = df["target"]
```

Common mistake:
Including the target column in X causes target leakage.

Verify:

```python
assert "target" not in X.columns
assert len(X) == len(y)
```

## 1.2 Handle Missing Values

Numerical columns can use median imputation. Categorical columns can use most-frequent imputation.

```python
from sklearn.impute import SimpleImputer

numeric_imputer = SimpleImputer(strategy="median")
categorical_imputer = SimpleImputer(strategy="most_frequent")
```

Fit imputers on training data only. Use the fitted imputers to transform validation and test data.

## 1.3 Scale Numerical Features

```python
from sklearn.preprocessing import StandardScaler

scaler = StandardScaler()

X_train_scaled = scaler.fit_transform(X_train)
X_test_scaled = scaler.transform(X_test)
```

Never fit the scaler independently on test data.

Tree-based models such as DecisionTreeClassifier and RandomForestClassifier generally do not require standard feature scaling. Distance-based and gradient-based algorithms may benefit from scaling.

## 1.4 Encode Categorical Features

For nominal categories:

```python
from sklearn.preprocessing import OneHotEncoder

encoder = OneHotEncoder(
    handle_unknown="ignore",
    sparse_output=False
)
```

For ordinal categories with a meaningful order, consider OrdinalEncoder.

Do not use arbitrary integer codes for nominal categories when that would incorrectly introduce an ordinal relationship.

---

# 2. ColumnTransformer for Mixed Data

When a dataset contains both numerical and categorical columns, use ColumnTransformer to apply different transformations.

```python
import pandas as pd

from sklearn.compose import ColumnTransformer
from sklearn.impute import SimpleImputer
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler

numeric_features = ["age", "salary"]
categorical_features = ["city", "department"]

numeric_pipeline = Pipeline([
    ("imputer", SimpleImputer(strategy="median")),
    ("scaler", StandardScaler())
])

categorical_pipeline = Pipeline([
    ("imputer", SimpleImputer(strategy="most_frequent")),
    ("encoder", OneHotEncoder(handle_unknown="ignore"))
])

preprocessor = ColumnTransformer(
    transformers=[
        ("numeric", numeric_pipeline, numeric_features),
        ("categorical", categorical_pipeline, categorical_features)
    ]
)
```

Important:
- Each transformer has a unique name.
- Numerical and categorical columns are selected separately.
- The transformer learns preprocessing statistics during fitting.
- Columns not specified are dropped by default.
- Use `remainder="passthrough"` to retain unspecified columns.

Common errors:
- `KeyError` when specified column names do not exist.
- Shape errors when the input DataFrame does not match the expected columns.
- Unknown-category errors if the encoder is not configured to handle unseen values.

---

# 3. Complete Preprocessing and Model Pipeline

Use Pipeline to combine preprocessing and model training.

```python
from sklearn.pipeline import Pipeline
from sklearn.ensemble import RandomForestClassifier

model_pipeline = Pipeline([
    ("preprocessor", preprocessor),
    ("classifier", RandomForestClassifier(random_state=42))
])

model_pipeline.fit(X_train, y_train)

predictions = model_pipeline.predict(X_test)
```

Benefits:
- Preprocessing and model fitting are executed consistently.
- Cross-validation can include preprocessing safely.
- Test data receives the same transformations learned from training data.
- Reduces the risk of data leakage.
- The entire pipeline can be saved as one object.

Important:
Call `fit()` on training data. Call `predict()` on new or test data.

---

# 4. Train-Test Split and Data Leakage

Correct workflow:

```python
from sklearn.model_selection import train_test_split

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42,
    stratify=y
)
```

Then fit the preprocessing and model pipeline:

```python
model_pipeline.fit(X_train, y_train)
predictions = model_pipeline.predict(X_test)
```

Incorrect workflow:

```python
# Incorrect: learns preprocessing statistics from all data
X_scaled = scaler.fit_transform(X)

X_train, X_test, y_train, y_test = train_test_split(
    X_scaled, y, test_size=0.2
)
```

Why incorrect:
The scaler has already learned information from the test data. This is data leakage.

Always split first, then fit preprocessing on training data.

---

# 5. Classification Model Evaluation

```python
from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    f1_score,
    confusion_matrix,
    classification_report
)

predictions = model_pipeline.predict(X_test)

accuracy = accuracy_score(y_test, predictions)
precision = precision_score(
    y_test,
    predictions,
    zero_division=0
)
recall = recall_score(
    y_test,
    predictions,
    zero_division=0
)
f1 = f1_score(
    y_test,
    predictions,
    zero_division=0
)

matrix = confusion_matrix(y_test, predictions)
```

Important:
- `y_test` contains actual labels.
- `predictions` contains predicted class labels.
- Both must contain corresponding samples.
- For multiclass classification, specify an appropriate averaging strategy such as `average="macro"` or `average="weighted"` when calculating precision, recall, and F1.

For imbalanced classification, accuracy alone may be misleading.

---

# 6. Regression Model Evaluation

```python
from sklearn.metrics import (
    mean_absolute_error,
    mean_squared_error,
    r2_score
)

predictions = model_pipeline.predict(X_test)

mae = mean_absolute_error(y_test, predictions)
mse = mean_squared_error(y_test, predictions)
rmse = mean_squared_error(y_test, predictions) ** 0.5
r2 = r2_score(y_test, predictions)
```

Important:
- MAE is the mean absolute prediction error.
- MSE is the mean squared prediction error.
- RMSE is the square root of MSE.
- R² measures the model's performance relative to predicting the target mean.

Use `root_mean_squared_error()` where supported by the installed scikit-learn version.

---

# 7. Model Saving and Loading

Use joblib for serializing trained scikit-learn objects.

```python
import joblib

joblib.dump(model_pipeline, "model_pipeline.pkl")
```

Load the saved object:

```python
loaded_pipeline = joblib.load("model_pipeline.pkl")

predictions = loaded_pipeline.predict(new_data)
```

Important:
- Save the fitted preprocessing and estimator together when possible.
- New input data must contain the expected feature columns.
- Keep compatible versions of Python and dependent libraries.
- Only load serialized files from trusted sources. Loading pickle/joblib files can execute arbitrary code.

---

# 8. Feature Name and Output Shape Handling

After preprocessing, the output may be a NumPy array or sparse matrix rather than a Pandas DataFrame.

Do not assume the transformed output retains the original column names.

Use:

```python
feature_names = preprocessor.get_feature_names_out()
```

For a sparse matrix:

```python
dense_array = sparse_matrix.toarray()
```

Only convert to dense when memory usage is acceptable.

Check output dimensions:

```python
transformed = preprocessor.fit_transform(X_train)

print(transformed.shape)
```

The number of output columns may increase after one-hot encoding.

---

# 9. General Machine Learning Pipeline Debugging

When a preprocessing or model pipeline fails:

1. Inspect the original DataFrame columns.
2. Verify that numerical and categorical feature lists are correct.
3. Check missing values and data types.
4. Verify that X and y have matching sample counts.
5. Inspect transformed feature dimensions.
6. Ensure the preprocessor is fitted before calling transform.
7. Ensure the model is fitted before calling predict.
8. Check whether train and test data contain unseen categories.
9. Check for data leakage.
10. Verify that the evaluation metric matches the task type.
