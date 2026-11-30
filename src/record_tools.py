
def merge_rows(rows, key, conflict_policy="reject_duplicates"):
    """
    Merge dictionaries using a key and resolve duplicates.
    """

    valid_policies = {
        "preserve_original",
        "prefer_incoming",
        "reject_duplicates"
    }

    if conflict_policy not in valid_policies:
        raise ValueError("Invalid conflict policy.")

    merged = {}

    for row in rows:
        record_key = row[key]

        if record_key in merged:
            if conflict_policy == "reject_duplicates":
                raise ValueError("Duplicate record encountered.")

            if conflict_policy == "preserve_original":
                continue

        merged[record_key] = row

    return list(merged.values())
