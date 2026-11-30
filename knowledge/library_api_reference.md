
# Python Library API Reference

This document contains practical API usage patterns and common parameter behaviour for Python libraries used in data analysis, machine learning, and visualization.

The examples target modern Python data-science environments. Check installed library versions before applying version-sensitive APIs.

---

# 1. Pandas API Reference

## 1.1 DataFrame Selection and Indexing

- `df.loc[row_labels, column_labels]` performs label-based selection.
- `df.iloc[row_positions, column_positions]` performs integer-position-based selection.
- `df["column"]` selects one column as a Series.
- `df[["col1", "col2"]]` selects multiple columns as a DataFrame.
- `df.loc[df["age"] > 25, ["name", "age"]]` filters rows and selects columns.
- `.loc` uses index labels, while `.iloc` uses zero-based integer positions.

Example:

```python
selected = df.loc[df["age"] > 25, ["name", "age"]]
first_three_rows = df.iloc[:3]
```

Common mistake:
Using `df.loc[0]` when the DataFrame index does not contain label 0. Use `df.iloc[0]` to select the first row by position.

## 1.2 Missing Value Handling

- `df.isna()` identifies missing values.
- `df.isna().sum()` counts missing values per column.
- `df.dropna()` removes rows containing missing values by default.
- `df.dropna(subset=["age"])` removes rows where age is missing.
- `df.fillna(value)` fills missing values.
- `df["age"].fillna(df["age"].median())` fills missing numerical values using the median.
- `df.ffill()` propagates the previous valid value forward.
- `df.bfill()` propagates the next valid value backward.

Important:
`None`, `NaN`, and `pd.NA` can have different comparison behaviour. Use `isna()` and `notna()` rather than checking missing values with equality.

Example:

```python
df["salary"] = df["salary"].fillna(df["salary"].median())
df = df.dropna(subset=["customer_id"])
```

## 1.3 Data Type Conversion

- `df.astype()` converts a column or DataFrame to a specified dtype.
- `pd.to_numeric(series, errors="coerce")` converts invalid numerical values to NaN.
- `pd.to_datetime(series, errors="coerce")` converts values to datetime.
- `df.convert_dtypes()` attempts to use suitable nullable pandas dtypes.

Example:

```python
df["amount"] = pd.to_numeric(df["amount"], errors="coerce")
df["date"] = pd.to_datetime(df["date"], errors="coerce")
```

Common mistake:
Calling `astype(int)` on a column containing NaN can raise an error. Clean missing values first or use a nullable integer dtype such as `"Int64"`.

## 1.4 Merge and Join Operations

- `pd.merge(left, right, on="id", how="inner")` performs a relational join.
- Supported join types include `inner`, `left`, `right`, and `outer`.
- `left_on` and `right_on` specify different key-column names.
- `suffixes=("_left", "_right")` distinguishes overlapping non-key columns.
- `validate="one_to_one"` checks uniqueness on both sides.
- `validate="many_to_one"` checks that the right-side join keys are unique.
- `indicator=True` adds a column identifying the source of each merged row.

Example:

```python
result = pd.merge(
    customers,
    orders,
    on="customer_id",
    how="left",
    validate="one_to_many"
)
```

Important:
Duplicate join keys can multiply rows. If a key appears three times in the left DataFrame and twice in the right DataFrame, the join can produce six matching rows for that key.

## 1.5 Concatenation

Use `pd.concat()` to combine DataFrames or Series.

```python
combined = pd.concat(
    [df1, df2],
    ignore_index=True
)
```

- `axis=0` combines rows.
- `axis=1` combines columns.
- `ignore_index=True` creates a new integer index along the concatenation axis.
- `join="inner"` keeps only shared labels on the other axis.
- `join="outer"` keeps the union of labels on the other axis.

Avoid repeatedly concatenating inside a loop. Collect DataFrames in a list and concatenate once.

## 1.6 GroupBy Operations

`groupby()` splits data into groups and supports aggregation, transformation, and filtering.

```python
summary = df.groupby("department").agg(
    total_salary=("salary", "sum"),
    average_salary=("salary", "mean"),
    employee_count=("employee_id", "count")
).reset_index()
```

Important distinctions:

- `agg()` produces summary values per group.
- `transform()` returns results aligned with the original rows.
- `filter()` keeps or removes entire groups based on a condition.
- `size()` counts rows in each group.
- `count()` counts non-missing values in each column.

Example:

```python
df["department_average"] = (
    df.groupby("department")["salary"].transform("mean")
)
```

---

# 2. NumPy API Reference

## 2.1 Array Shapes and Dimensions

- `np.array(data)` creates an ndarray.
- `arr.shape` returns the dimensions of the array.
- `arr.ndim` returns the number of dimensions.
- `arr.size` returns the total number of elements.
- `arr.reshape(rows, columns)` changes the shape without changing the data.
- `arr.flatten()` returns a flattened copy.
- `arr.ravel()` returns a flattened array, often as a view when possible.

Example:

```python
arr = np.array([[1, 2, 3], [4, 5, 6]])

print(arr.shape)  # (2, 3)
print(arr.ndim)   # 2
print(arr.size)   # 6
```

Common error:
`ValueError: cannot reshape array of size X into shape Y`

Cause:
The requested dimensions do not contain the same total number of elements.

## 2.2 Axis Behaviour

For a two-dimensional array:

- `axis=0` operates down rows, producing one result per column.
- `axis=1` operates across columns, producing one result per row.
- Omitting `axis` usually operates across all elements.

Example:

```python
arr = np.array([[1, 2, 3], [4, 5, 6]])

column_sums = np.sum(arr, axis=0)  # [5, 7, 9]
row_sums = np.sum(arr, axis=1)     # [6, 15]
total = np.sum(arr)                # 21
```

## 2.3 Broadcasting

NumPy broadcasting allows operations between arrays with compatible shapes.

Two dimensions are compatible when:
- They are equal, or
- One of them is 1.

Dimensions are compared from right to left. Missing leading dimensions are treated as 1.

Example:

```python
matrix = np.array([[1, 2, 3], [4, 5, 6]])
vector = np.array([10, 20, 30])

result = matrix + vector
```

The vector is broadcast across both rows.

Common error:
`ValueError: operands could not be broadcast together with shapes`

Cause:
The dimensions are not compatible under broadcasting rules.

## 2.4 Boolean Indexing

Boolean masks select elements satisfying a condition.

```python
arr = np.array([10, 20, 30, 40])

mask = arr > 20
filtered = arr[mask]  # [30, 40]
```

Multiple conditions:
- Use `&` for logical AND.
- Use `|` for logical OR.
- Use `~` for logical NOT.
- Put each comparison in parentheses.

```python
filtered = arr[(arr > 10) & (arr < 40)]
```

Do not use Python's `and` or `or` directly between NumPy arrays.

## 2.5 Numerical Operations

- `np.mean(arr, axis=...)` calculates the mean.
- `np.median(arr, axis=...)` calculates the median.
- `np.std(arr)` calculates standard deviation.
- `np.var(arr)` calculates variance.
- `np.min(arr)` and `np.max(arr)` calculate extrema.
- `np.argmax(arr)` returns the index of the maximum.
- `np.unique(arr, return_counts=True)` returns unique values and their counts.
- `np.where(condition, x, y)` selects values based on a condition.
- `np.clip(arr, minimum, maximum)` restricts values to a range.

---

# 3. Scikit-learn API Reference

## 3.1 Train-Test Split

Use `train_test_split()` to divide features and labels.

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

- `test_size=0.2` reserves 20% for testing.
- `random_state` makes the split reproducible.
- `stratify=y` preserves class proportions for classification.

Important:
For classification, stratification can fail when a class has too few samples. Inspect class counts before splitting.

## 3.2 Feature Scaling

- `StandardScaler` transforms features to approximately zero mean and unit variance.
- `MinMaxScaler` scales features to a specified range, by default 0 to 1.
- `RobustScaler` uses median and interquartile range and is less sensitive to outliers.

Example:

```python
from sklearn.preprocessing import StandardScaler

scaler = StandardScaler()
X_train_scaled = scaler.fit_transform(X_train)
X_test_scaled = scaler.transform(X_test)
```

Important:
Fit the scaler only on training data. Calling `fit_transform()` on the test set leaks test-set information into preprocessing.

## 3.3 Categorical Encoding

`OneHotEncoder` converts categorical values into binary columns.

```python
from sklearn.preprocessing import OneHotEncoder

encoder = OneHotEncoder(
    handle_unknown="ignore",
    sparse_output=False
)

encoded = encoder.fit_transform(
    [["red"], ["blue"], ["green"]]
)
```

- `handle_unknown="ignore"` prevents errors for unseen categories during transform.
- `sparse_output=False` requests a dense output.
- `categories_` stores the categories learned during fitting.
- `get_feature_names_out()` returns generated feature names.

`OrdinalEncoder` maps categories to integer codes. It should only be used when ordinal encoding is appropriate for the problem.

## 3.4 Simple Imputation

`SimpleImputer` fills missing feature values.

```python
from sklearn.impute import SimpleImputer

imputer = SimpleImputer(strategy="median")

X_train_imputed = imputer.fit_transform(X_train)
X_test_imputed = imputer.transform(X_test)
```

Common strategies:
- `"mean"`: mean of each feature.
- `"median"`: median of each feature.
- `"most_frequent"`: most frequent value.
- `"constant"`: a specified fill value.

Fit the imputer on training data only.

## 3.5 Model Evaluation

Classification metrics:

```python
from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    f1_score,
    confusion_matrix,
    classification_report
)
```

Regression metrics:

```python
from sklearn.metrics import (
    mean_absolute_error,
    mean_squared_error,
    r2_score
)
```

Important:
- Accuracy can be misleading for imbalanced classification datasets.
- Precision measures the fraction of predicted positives that are correct.
- Recall measures the fraction of actual positives detected.
- F1-score is the harmonic mean of precision and recall.
- Confusion matrices compare actual and predicted classes.
- R² is not necessarily bounded below by zero.

---

# 4. Matplotlib API Reference

## 4.1 Figure and Axes

Use the object-oriented interface for reliable plot construction.

```python
import matplotlib.pyplot as plt

fig, ax = plt.subplots(figsize=(8, 5))

ax.plot([1, 2, 3], [10, 20, 15])
ax.set_title("Sales Trend")
ax.set_xlabel("Month")
ax.set_ylabel("Sales")

fig.tight_layout()
```

- `fig` represents the entire figure.
- `ax` represents an individual plotting area.
- `plt.subplots()` creates a figure and one or more Axes.
- `ax.plot()` creates a line plot.
- `ax.scatter()` creates a scatter plot.
- `ax.bar()` creates a bar chart.
- `ax.hist()` creates a histogram.

## 4.2 Multiple Subplots

```python
fig, axes = plt.subplots(1, 2, figsize=(12, 4))

axes[0].plot([1, 2, 3], [2, 4, 6])
axes[0].set_title("Line Plot")

axes[1].bar(["A", "B", "C"], [10, 20, 15])
axes[1].set_title("Bar Plot")

fig.tight_layout()
```

Common mistake:
When multiple subplots are created, `axes` may be an array rather than a single Axes object. Use the appropriate index such as `axes[0]`.

## 4.3 Saving and Closing Figures

```python
fig.savefig("chart.png", dpi=300, bbox_inches="tight")
plt.close(fig)
```

- `savefig()` saves the figure.
- `dpi` controls resolution.
- `bbox_inches="tight"` reduces unnecessary whitespace.
- `plt.close(fig)` releases the figure.

For headless execution, use a non-interactive backend such as `Agg` before importing `pyplot`:

```python
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
```

---

# 5. Seaborn API Reference

## 5.1 Distribution Plots

`sns.histplot()` visualizes numerical distributions.

```python
import seaborn as sns

sns.histplot(
    data=df,
    x="age",
    bins=20,
    kde=True
)
```

- `bins` controls histogram bins.
- `kde=True` overlays a kernel density estimate.
- `hue` separates distributions by a categorical variable.
- `stat="density"` displays density rather than raw counts.

## 5.2 Categorical Plots

`sns.countplot()` displays observation counts for categories.

```python
sns.countplot(
    data=df,
    x="department",
    hue="department"
)
```

`sns.barplot()` displays an estimate of a numerical variable for each category.

```python
sns.barplot(
    data=df,
    x="department",
    y="salary",
    errorbar=None
)
```

Important distinction:
- `countplot()` counts observations.
- `barplot()` estimates a numerical statistic, mean by default.

In modern Seaborn, use `errorbar` rather than the deprecated `ci` parameter.

## 5.3 Relationship Plots

```python
sns.scatterplot(
    data=df,
    x="experience",
    y="salary",
    hue="department"
)

sns.lineplot(
    data=df,
    x="month",
    y="sales",
    hue="region"
)
```

- `scatterplot()` shows relationships between two numerical variables.
- `lineplot()` displays trends and can aggregate repeated observations.
- `hue` maps a variable to color.
- `style` maps a variable to marker or line style.

## 5.4 Correlation Heatmap

```python
correlation = df.select_dtypes(include="number").corr()

sns.heatmap(
    correlation,
    annot=True,
    cmap="coolwarm",
    fmt=".2f"
)
```

Important:
Correlation is calculated for numerical columns. Non-numeric columns should be excluded or encoded appropriately before correlation analysis.
