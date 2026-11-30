
# record_tools API Documentation

## merge_rows()

The merge_rows() function combines a list of dictionaries using a
specified key and resolves duplicate records using conflict_policy.

### Function signature

merge_rows(rows, key, conflict_policy="reject_duplicates")

### Supported conflict policies

1. preserve_original

   Retains the first record encountered when duplicate keys exist.
   Later records with the same key are ignored.

2. prefer_incoming

   Retains the latest record encountered when duplicate keys exist.
   Each new record replaces the previously stored record.

3. reject_duplicates

   Raises a ValueError when a duplicate key is encountered.

### Important API constraints

The conflict_policy argument accepts only these exact values:

- preserve_original
- prefer_incoming
- reject_duplicates

Values such as "last", "overwrite", "keep_last", and "replace"
are not valid conflict policies.

### Common error

Passing an unsupported conflict_policy raises:

ValueError: Invalid conflict policy.

### Recommended implementation

To retain the latest record when duplicate keys occur, use:

merge_rows(rows, key, conflict_policy="prefer_incoming")
