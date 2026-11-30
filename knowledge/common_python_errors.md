
# Common Python Errors - Diagnosis and Resolution

This document describes common Python errors encountered during code execution, data processing, API usage, and machine learning.

Each section explains the error message, likely causes, diagnostic approach, and possible fixes.

---

# 1. TypeError

## 1.1 Unexpected Keyword Argument

Typical error:

```text
TypeError: function_name() got an unexpected keyword argument 'parameter'
```

Meaning:
A function or method was called with a keyword argument that is not present in its signature.

Possible causes:
- The argument name is incorrect.
- The argument was removed in a newer library version.
- The argument belongs to a different function.
- The installed library version does not support that argument.

Diagnostic steps:
1. Identify the exact function from the traceback.
2. Identify the unexpected argument.
3. Inspect the installed library version.
4. Check the function's current signature and migration documentation.
5. Replace the argument only after confirming the correct API.

Examples:

```python
# Incorrect in modern scikit-learn
OneHotEncoder(sparse=False)

# Correct
OneHotEncoder(sparse_output=False)
```

```python
# Incorrect: custom function does not accept keep
merge_rows(rows, key="id", keep="last")

# Correct when the documented signature uses conflict_policy
merge_rows(
    rows,
    key="id",
    conflict_policy="prefer_incoming"
)
```

Do not blindly rename an argument. Verify the actual function signature.

## 1.2 Unsupported Operand Types

Typical error:

```text
TypeError: unsupported operand type(s) for +: 'int' and 'str'
```

Meaning:
An operation was attempted on incompatible data types.

Possible causes:
- Numeric values are stored as strings.
- Input data contains unexpected types.
- A collection contains mixed data types.

Fix:

```python
values = ["10", "20", "30"]
numbers = [int(value) for value in values]
total = sum(numbers)
```

For Pandas:

```python
df["amount"] = pd.to_numeric(
    df["amount"],
    errors="coerce"
)
```

## 1.3 Object Is Not Callable

Typical error:

```text
TypeError: 'list' object is not callable
```

Meaning:
An object was used as though it were a function.

Possible causes:
- A variable shadows a function name.
- Parentheses were used instead of square brackets for indexing.
- A built-in function name was overwritten.

Example:

```python
# Incorrect
list = [1, 2, 3]
values = list()

# Correct
values = [1, 2, 3]
```

Avoid naming variables `list`, `dict`, `str`, `sum`, or `max`.

---

# 2. AttributeError

## 2.1 Missing Attribute or Method

Typical error:

```text
AttributeError: 'object' has no attribute 'method_name'
```

Meaning:
The object does not expose the requested attribute or method.

Possible causes:
- The method does not exist.
- The method was removed or renamed.
- The wrong object type is being used.
- A variable contains `None` instead of the expected object.
- A library version changed its API.

Diagnostic steps:
1. Identify the object type.
2. Inspect the failing attribute.
3. Check whether the API changed between library versions.
4. Verify that the correct object was created.
5. Use the documented replacement.

Example:

```python
# Removed from Pandas 2.0+
df.append(other_df)

# Replacement
pd.concat([df, other_df], ignore_index=True)
```

## 2.2 NoneType Has No Attribute

Typical error:

```text
AttributeError: 'NoneType' object has no attribute '...'
```

Meaning:
A variable expected to contain an object actually contains `None`.

Possible causes:
- A function returned no value.
- A lookup did not find a matching object.
- A method modified an object in place and returned None.
- An API call returned no result.

Example:

```python
# Incorrect
result = my_list.sort()
print(result)

# Correct
my_list.sort()
print(my_list)
```

Important:
Some methods mutate objects in place and return None. Do not assign their return values unless the API explicitly returns a new object.

---

# 3. ImportError and ModuleNotFoundError

## 3.1 ModuleNotFoundError

Typical error:

```text
ModuleNotFoundError: No module named 'package_name'
```

Meaning:
Python cannot locate the requested module in the active import environment.

Possible causes:
- The package is not installed.
- The wrong virtual environment is active.
- The package name is different from the import name.
- The Python interpreter differs from the one used to install the package.

Diagnostic commands:

```bash
python -c "import sys; print(sys.executable)"
python -m pip show package_name
python -m pip list
```

Install using the active interpreter:

```bash
python -m pip install package_name
```

Important:
A distribution package name and its import name may differ.

Examples:
- Distribution: `scikit-learn`; import: `sklearn`.
- Distribution: `Pillow`; import: `PIL`.
- Distribution: `opencv-python`; import: `cv2`.

## 3.2 ImportError: Cannot Import Name

Typical error:

```text
ImportError: cannot import name 'ClassName' from 'package_name'
```

Possible causes:
- The class or function was moved.
- The installed version does not expose that symbol.
- A circular import exists.
- A local file shadows the installed package.

Diagnostic steps:
1. Check the package version.
2. Check official migration documentation.
3. Inspect the package's module structure.
4. Look for local files with names matching imported packages.
5. Check for circular imports.

Example:
In Pydantic V2, BaseSettings is provided by the separate `pydantic-settings` package.

```python
from pydantic_settings import BaseSettings
```

---

# 4. ValueError

## 4.1 Incorrect Array Shape

Typical error:

```text
ValueError: Found input variables with inconsistent numbers of samples
```

Meaning:
Features and labels have different numbers of samples.

Example:

```python
print(X.shape)
print(y.shape)

assert len(X) == len(y)
```

Possible causes:
- Rows were removed from only one dataset.
- Features and labels were split separately.
- Data filtering was inconsistent.
- A reshape operation changed the sample dimension.

## 4.2 Invalid Shape for Reshape

Typical error:

```text
ValueError: cannot reshape array of size 12 into shape (5, 3)
```

Meaning:
The requested shape requires a different number of elements.

Fix:

```python
arr = np.array([1, 2, 3, 4, 5, 6])
reshaped = arr.reshape(2, 3)
```

The product of the requested dimensions must equal the total number of elements.

## 4.3 Unknown Categories During Encoding

Possible error:

```text
ValueError: Found unknown categories during transform
```

Meaning:
A categorical encoder encountered a value that was not present during fitting.

Possible causes:
- Test data contains a new category.
- Training data did not include all possible categories.
- The encoder was fitted separately on training and test data.

Fix:

```python
encoder = OneHotEncoder(
    handle_unknown="ignore",
    sparse_output=False
)

encoder.fit(X_train)
X_test_encoded = encoder.transform(X_test)
```

Never fit an encoder independently on test data when it is intended to use the training feature schema.

## 4.4 Empty Input or Invalid Data

Typical error:

```text
ValueError: Found array with 0 sample(s)
```

Meaning:
A machine-learning estimator received an empty dataset.

Diagnostic steps:
- Check the shape of the input.
- Check whether filtering removed every row.
- Validate input before calling the estimator.

Example:

```python
if len(X) == 0:
    raise ValueError("Training data cannot be empty")
```

---

# 5. KeyError

Typical error:

```text
KeyError: 'column_name'
```

Meaning:
A dictionary key, DataFrame column, or index label does not exist.

For Pandas, inspect available columns:

```python
print(df.columns.tolist())
```

Check before selection:

```python
if "salary" not in df.columns:
    raise KeyError("Required column 'salary' is missing")
```

For optional dictionary keys:

```python
value = record.get("salary", 0)
```

Do not silently replace required missing columns with defaults unless the task explicitly permits it.

---

# 6. IndexError

Typical error:

```text
IndexError: list index out of range
```

Meaning:
An index was accessed outside the valid range.

Possible causes:
- Empty lists.
- Incorrect loop boundaries.
- Assuming a search always succeeds.
- Off-by-one errors.

Safe access:

```python
if values:
    first = values[0]
```

For a search result:

```python
matches = [x for x in values if x == target]

if matches:
    result = matches[0]
```

---

# 7. ZeroDivisionError

Typical error:

```text
ZeroDivisionError: division by zero
```

Meaning:
A calculation attempted to divide by zero.

Possible causes:
- Empty denominators.
- Normalization with identical minimum and maximum values.
- Metrics with zero predicted positives.
- Incorrect aggregation.

Fix:

```python
if denominator == 0:
    result = 0
else:
    result = numerator / denominator
```

For min-max normalization:

```python
if maximum == minimum:
    normalized = [0.0] * len(values)
else:
    normalized = [
        (x - minimum) / (maximum - minimum)
        for x in values
    ]
```

---

# 8. FileNotFoundError and PermissionError

## 8.1 FileNotFoundError

Typical error:

```text
FileNotFoundError: [Errno 2] No such file or directory
```

Possible causes:
- Incorrect path.
- Relative path resolved from an unexpected working directory.
- File does not exist.
- Incorrect filename or extension.

Diagnostic:

```python
import os

print(os.getcwd())
print(os.path.abspath("data.csv"))
print(os.path.exists("data.csv"))
```

Use `pathlib` for path handling:

```python
from pathlib import Path

file_path = Path("data") / "input.csv"

if not file_path.exists():
    raise FileNotFoundError(file_path)
```

## 8.2 PermissionError

Typical error:

```text
PermissionError: [Errno 13] Permission denied
```

Possible causes:
- Insufficient file permissions.
- File is locked by another process.
- Attempting to write into a protected directory.
- Attempting to open a directory as a file.

Verify the path and permissions before retrying.

---

# 9. JSON Serialization Errors

Typical error:

```text
TypeError: Object of type int64 is not JSON serializable
```

Meaning:
The JSON encoder cannot directly serialize certain third-party objects.

Examples:
- NumPy integer and floating-point scalars.
- NumPy arrays.
- Sets.
- Pandas timestamps.

Conversions:

```python
payload = {
    "count": int(np_value),
    "score": float(np_score),
    "values": np_array.tolist(),
    "items": sorted(list(my_set))
}

json_text = json.dumps(payload)
```

For Pandas timestamps:

```python
payload["date"] = timestamp.isoformat()
```

Important:
Convert values into JSON-compatible Python types before serialization.

---

# 10. General Error Diagnosis Rules

When repairing code, follow these steps:

1. Read the complete traceback rather than relying only on the last line.
2. Locate the first traceback frame that belongs to the user's application code.
3. Identify the exact function, method, class, or variable involved.
4. Determine whether the problem is caused by syntax, incorrect logic, invalid input, an API mismatch, or an environment issue.
5. Check installed package versions when library compatibility is involved.
6. Verify the actual API signature before changing arguments.
7. Prefer documented APIs over guessed alternatives.
8. Make the smallest change that addresses the root cause.
9. Re-run the original failing input.
10. Run additional edge-case tests to ensure the repair has not introduced regressions.

Do not suppress exceptions or replace failing operations with hardcoded outputs merely to make tests pass.
