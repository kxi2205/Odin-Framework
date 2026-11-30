# ODIN Knowledge Base - Error-Fix Examples

This file contains curated error-fix examples for the ODIN Adaptive RAG system.
Format: Each example has a category, error, and fix.

# Example: Pandas DataFrame append deprecated and removed
Category: version_specific
Error:
```
AttributeError: 'DataFrame' object has no attribute 'append'
```
Fix:
```python
import pandas as pd
# DataFrame.append() was removed in pandas 2.0+.
# Use pd.concat() instead:
df = pd.concat([df, pd.DataFrame([new_row])], ignore_index=True)
```

# Example: Pandas DataFrame iteritems removed
Category: version_specific
Error:
```
AttributeError: 'DataFrame' object has no attribute 'iteritems'
```
Fix:
```python
# DataFrame.iteritems() was removed in pandas 2.0+.
# Use df.items() instead:
for col_name, series in df.items():
    print(col_name, series.tolist())
```

# Example: Pandas DataFrame applymap removed in pandas 3
Category: version_specific
Error:
```
AttributeError: 'DataFrame' object has no attribute 'applymap'
```
Fix:
```python
# DataFrame.applymap() was deprecated in pandas 2.1 and removed in pandas 3.0.
# Use DataFrame.map() instead:
df = df.map(lambda x: x * 2)
```

# Example: Pandas fillna method argument removed
Category: version_specific
Error:
```
TypeError: NDFrame.fillna() got an unexpected keyword argument 'method'
```
Fix:
```python
# fillna(method='ffill') / fillna(method='bfill') was deprecated in pandas 2.1 and removed in pandas 3.0.
# Use df.ffill() or df.bfill() directly:
df_filled = df.ffill()
```

# Example: NumPy np.int and np.float removed
Category: version_specific
Error:
```
AttributeError: module 'numpy' has no attribute 'int'
```
Fix:
```python
import numpy as np
# Aliases np.int, np.float, np.bool were removed in NumPy 1.24+.
# Use built-in int/float/bool or explicit np.int64 / np.float64:
arr = np.array([1, 2, 3], dtype=np.int64)
```

# Example: NumPy trapz removed in NumPy 2
Category: version_specific
Error:
```
AttributeError: module 'numpy' has no attribute 'trapz'
```
Fix:
```python
import numpy as np
# np.trapz was deprecated in NumPy 2.0 and removed in NumPy 2.4+.
# Use np.trapezoid(y, x) instead:
area = np.trapezoid(y, x)
```

# Example: NumPy in1d removed in NumPy 2
Category: version_specific
Error:
```
AttributeError: module 'numpy' has no attribute 'in1d'
```
Fix:
```python
import numpy as np
# np.in1d was deprecated and removed in NumPy 2.x.
# Use np.isin(element, test_elements) instead:
mask = np.isin(arr, targets)
```

# Example: NumPy matrix deprecated
Category: version_specific
Error:
```
PendingDeprecationWarning: the matrix subclass is not the recommended way
```
Fix:
```python
import numpy as np
# Use np.array and @ operator for matrix multiplication instead of np.matrix:
m1 = np.array([[1, 2], [3, 4]])
m2 = np.array([[5, 6], [7, 8]])
product = m1 @ m2
```

# Example: Scikit-learn OneHotEncoder sparse parameter removed
Category: version_specific
Error:
```
TypeError: OneHotEncoder.__init__() got an unexpected keyword argument 'sparse'
```
Fix:
```python
from sklearn.preprocessing import OneHotEncoder
# The `sparse` parameter was removed in scikit-learn 1.4+.
# Use `sparse_output=False` instead:
enc = OneHotEncoder(sparse_output=False)
```

# Example: Pydantic v2 model_dump replaces dict and field_validator replaces validator
Category: version_specific
Error:
```
AttributeError: 'MyModel' object has no attribute 'parse_obj'
```
Fix:
```python
from pydantic import BaseModel, field_validator
# In Pydantic v2, use model_validate() instead of parse_obj(),
# model_dump() instead of dict(), and @field_validator instead of @validator.
```

# Example: Requests timeout not set
Category: library_api
Error:
```
The request hangs indefinitely without returning
```
Fix:
```python
import requests
# Always pass timeout=(connect, read) or timeout=seconds:
response = requests.get(url, timeout=10)
response.raise_for_status()
```

# Example: Pandas read_csv wrong separator
Category: library_api
Error:
```
ParserError: Error tokenizing data. C error: Expected 3 fields, saw 5
```
Fix:
```python
import pandas as pd
# Specify the exact delimiter with sep= (e.g., '\t' or ';'):
df = pd.read_csv('file.csv', sep=';')
```

# Example: Pandas groupby agg named aggregation syntax
Category: library_api
Error:
```
TypeError: DataFrameGroupBy.agg() got an unexpected keyword argument
```
Fix:
```python
import pandas as pd
# Use NamedAgg tuples (column_name, aggfunc) with groupby().agg():
summary = df.groupby('group', as_index=False).agg(
    total=('value', 'sum'),
    avg=('value', 'mean'),
)
```

# Example: Dictionary KeyError vs get and defaultdict
Category: library_api
Error:
```
KeyError: 'missing_key'
```
Fix:
```python
from collections import defaultdict
# Use dict.get(key, default) or collections.defaultdict(int) for safe lookup:
counts = defaultdict(int)
counts['missing_key'] += 1
```

# Example: JSON serialization of NumPy scalar or set
Category: library_api
Error:
```
TypeError: Object of type int64 is not JSON serializable
```
Fix:
```python
import json
# Convert NumPy scalars using .item() or sets using list() before json.dumps:
payload = {"val": int(np_val), "items": sorted(list(my_set))}
text = json.dumps(payload)
```

# Example: itertools groupby requires sorted data
Category: uncommon_pattern
Error:
```
itertools.groupby produces unexpected groups
```
Fix:
```python
from itertools import groupby
# itertools.groupby only groups consecutive equal keys.
# Always sort by the same key function first:
data = ['apple', 'banana', 'apple', 'cherry']
counts = {k: len(list(g)) for k, g in groupby(sorted(data))}
```

# Example: functools.reduce with empty sequence
Category: uncommon_pattern
Error:
```
TypeError: reduce() of empty sequence with no initial value
```
Fix:
```python
from functools import reduce
# Always supply an initializer as the third argument when the iterable may be empty:
result = reduce(lambda x, y: x + y, numbers, 0)
```

# Example: asyncio run cannot be called from running event loop
Category: uncommon_pattern
Error:
```
RuntimeError: asyncio.run() cannot be called from a running event loop
```
Fix:
```python
import asyncio
# Inside an async function, await coroutines directly or use asyncio.create_task / asyncio.gather.
# Only call asyncio.run() from top-level synchronous code:
async def main():
    results = await asyncio.gather(coro_a(), coro_b())
    return results
```

# Example: heapq tie-breaking with uncomparable objects
Category: uncommon_pattern
Error:
```
TypeError: '<' not supported between instances of 'dict' and 'dict'
```
Fix:
```python
import heapq
# When pushing (priority, payload) tuples into heapq where priorities may tie,
# include a monotonically increasing counter as tie-breaker: (priority, idx, payload).
heap = []
for idx, (prio, obj) in enumerate(items):
    heapq.heappush(heap, (prio, idx, obj))
```

# Example: collections.abc MutableMapping requires five abstract methods
Category: uncommon_pattern
Error:
```
TypeError: Can't instantiate abstract class CustomDict without an implementation for abstract methods '__delitem__', '__iter__', '__len__'
```
Fix:
```python
from collections.abc import MutableMapping
# Subclassing MutableMapping requires implementing:
# __getitem__, __setitem__, __delitem__, __iter__, and __len__.
```


# Example: Pandas merge creates unexpected duplicate rows
Category: library_api
Error:
```
Unexpected increase in row count after pandas merge
```
Fix:
```python
# Duplicate keys on both sides can create many-to-many matches.
# Check key uniqueness before merging:
print(left["id"].duplicated().sum())
print(right["id"].duplicated().sum())

# Validate the intended relationship:
result = pd.merge(
    left,
    right,
    on="id",
    how="left",
    validate="many_to_one"
)
```

# Example: Pandas chained assignment warning
Category: library_api
Error:
```
SettingWithCopyWarning: A value is trying to be set on a copy of a DataFrame
```
Fix:
```python
# Use .loc for explicit assignment:
df.loc[df["age"] > 30, "category"] = "Senior"

# If creating a separate DataFrame for modification:
filtered = df.loc[df["age"] > 30].copy()
filtered["category"] = "Senior"
```

# Example: Pandas KeyError for missing column
Category: library_api
Error:
```
KeyError: 'column_name'
```
Fix:
```python
# Inspect the actual column names:
print(df.columns.tolist())

# Remove accidental whitespace from column names:
df.columns = df.columns.str.strip()

# Verify required columns:
required = ["age", "salary"]
missing = set(required) - set(df.columns)

if missing:
    raise KeyError(f"Missing columns: {missing}")
```

# Example: Pandas numeric conversion with invalid strings
Category: library_api
Error:
```
ValueError: Unable to parse string
```
Fix:
```python
# Convert invalid numerical strings to NaN:
df["amount"] = pd.to_numeric(
    df["amount"],
    errors="coerce"
)
```

# Example: Pandas datetime parsing
Category: library_api
Error:
```
ValueError: time data does not match format
```
Fix:
```python
# Convert invalid date values to NaT:
df["date"] = pd.to_datetime(
    df["date"],
    errors="coerce"
)
```

# Example: NumPy broadcasting shape mismatch
Category: library_api
Error:
```
ValueError: operands could not be broadcast together with shapes
```
Fix:
```python
# Inspect array dimensions before arithmetic:
print(a.shape)
print(b.shape)

# Reshape only when dimensions represent the intended operation:
b = b.reshape(1, -1)
result = a + b
```

# Example: NumPy boolean indexing with multiple conditions
Category: library_api
Error:
```
ValueError: The truth value of an array with more than one element is ambiguous
```
Fix:
```python
# Use element-wise logical operators and parentheses:
mask = (arr > 10) & (arr < 50)

# Do not use Python 'and' or 'or' between NumPy arrays.
filtered = arr[mask]
```

# Example: Scikit-learn inconsistent sample counts
Category: library_api
Error:
```
ValueError: Found input variables with inconsistent numbers of samples
```
Fix:
```python
# Verify that feature and target sample counts match:
assert len(X) == len(y)

# Split features and target together:
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)
```

# Example: Scikit-learn unknown category during transform
Category: library_api
Error:
```
ValueError: Found unknown categories during transform
```
Fix:
```python
# Configure the encoder to ignore unseen categories:
encoder = OneHotEncoder(
    handle_unknown="ignore",
    sparse_output=False
)

# Fit on training data and transform test data:
encoder.fit(X_train)
X_test_encoded = encoder.transform(X_test)
```

# Example: Scikit-learn preprocessing data leakage
Category: uncommon_pattern
Error:
```
Unexpectedly high validation or test performance due to preprocessing leakage
```
Fix:
```python
# Split data before fitting preprocessing:
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# Fit only on training data:
scaler.fit(X_train)

# Apply learned transformation to test data:
X_test_scaled = scaler.transform(X_test)
```

# Example: Scikit-learn predict called before fitting
Category: library_api
Error:
```
NotFittedError: This estimator instance is not fitted yet
```
Fix:
```python
# Fit the estimator before prediction:
model.fit(X_train, y_train)

# Then predict:
predictions = model.predict(X_test)
```

# Example: Matplotlib Axes object has no attribute show
Category: library_api
Error:
```
AttributeError: 'Axes' object has no attribute 'show'
```
Fix:
```python
# Display using pyplot:
fig, ax = plt.subplots()
ax.plot([1, 2, 3], [4, 5, 6])
plt.show()

# In headless execution, save instead:
fig.savefig("plot.png")
plt.close(fig)
```

# Example: Seaborn barplot deprecated ci parameter
Category: version_specific
Error:
```
FutureWarning: The `ci` parameter is deprecated
```
Fix:
```python
# Modern Seaborn uses errorbar:
sns.barplot(
    data=df,
    x="department",
    y="salary",
    errorbar=("ci", 95)
)

# Use errorbar=None to hide uncertainty intervals.
```

# Example: Seaborn countplot versus barplot
Category: library_api
Error:
```
Incorrect aggregation when using barplot to count categorical observations
```
Fix:
```python
# countplot counts observations in each category:
sns.countplot(data=df, x="department")

# barplot estimates a numerical statistic:
sns.barplot(data=df, x="department", y="salary")
```

# Example: JSON serialization of Pandas Timestamp
Category: library_api
Error:
```
TypeError: Object of type Timestamp is not JSON serializable
```
Fix:
```python
# Convert Pandas timestamps to ISO-formatted strings:
payload = {
    "created_at": timestamp.isoformat()
}

json_text = json.dumps(payload)
```

# Example: FileNotFoundError caused by relative path
Category: common_error
Error:
```
FileNotFoundError: [Errno 2] No such file or directory
```
Fix:
```python
from pathlib import Path

# Resolve paths relative to a known directory:
base_dir = Path(__file__).resolve().parent
file_path = base_dir / "data" / "input.csv"

if not file_path.exists():
    raise FileNotFoundError(file_path)
```

# Example: ModuleNotFoundError due to incorrect import name
Category: common_error
Error:
```
ModuleNotFoundError: No module named 'sklearn'
```
Fix:
```python
# Install scikit-learn in the active Python environment:
# python -m pip install scikit-learn

# Import using its module name:
import sklearn
```
