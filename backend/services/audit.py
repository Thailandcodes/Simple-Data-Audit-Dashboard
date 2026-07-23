# Audit Service for comparing scanned values against expected values in a pandas DataFrame.
# Dataframe comes from the FileHandler class, and the audit column is specified by the user. 
# The service provides methods to retrieve expected values, clean scanned values, and perform the comparison, returning a summary of matched, missing, unknown, and duplicate values.

class AuditSession:
    def __init__(self, dataframe, audit_column):
        self.dataframe = dataframe
        self.audit_column = audit_column

    def get_expected_values(self):
        
        if self.audit_column not in self.dataframe.columns:
            raise ValueError(f"{self.audit_column} is not a valid column.") 

        # Ensures that the values are formatted consistently. 
        expected_values = (
            self.dataframe[self.audit_column]
            .dropna()
            .astype(str)
            .str.strip()
            .tolist()
        )

        return expected_values

    def clean_scanned_values(self, scanned_values):
        cleaned_values = []

        for value in scanned_values:
            clean_value = str(value).strip()

            if clean_value:
                cleaned_values.append(clean_value)

        return cleaned_values

    def compare(self, scanned_values):
        expected_values = self.get_expected_values()
        cleaned_scans = self.clean_scanned_values(scanned_values)

        expected_set = set(expected_values)
        scanned_set = set(cleaned_scans)

        matched = sorted(expected_set.intersection(scanned_set))
        missing = sorted(expected_set.difference(scanned_set))
        unknown = sorted(scanned_set.difference(expected_set))

        duplicate_scans = sorted([
            value for value in scanned_set
            if cleaned_scans.count(value) > 1
        ])

        return {
            "expected_count": len(expected_values),
            "scanned_count": len(cleaned_scans),
            "matched_count": len(matched),
            "missing_count": len(missing),
            "unknown_count": len(unknown),
            "duplicate_scan_count": len(duplicate_scans),
            "matched": matched,
            "missing": missing,
            "unknown": unknown,
            "duplicate_scans": duplicate_scans
        }

    def find_multiple_items_by_category(
    self,
    user_column,
    model_type_column,
    minimum_count=2
    ):
        if user_column not in self.dataframe.columns:
            raise ValueError(f"{user_column} is not a valid user column.")

        if model_type_column not in self.dataframe.columns:
            raise ValueError(f"{model_type_column} is not a valid model type column.")

        working_data = self.dataframe[
            [user_column, model_type_column]
        ].copy()

        working_data[user_column] = working_data[user_column].astype(str).str.strip()
        working_data[model_type_column] = working_data[model_type_column].astype(str).str.strip()

        # Get rid of empty or NaN values in the user column to avoid false positives in the grouping. 
        # This can be changed to show unassigned assets if desired, but for now, I have kept them out of the results to avoid confusion.
        working_data = working_data[
            (working_data[user_column] != "") &
            (working_data[user_column].str.lower() != "nan")
        ]

        grouped_data = (
            working_data
            .groupby([user_column, model_type_column])
            .size()
            .reset_index(name="device_count")
        )

        flagged_data = grouped_data[
            grouped_data["device_count"] >= minimum_count
        ]

        return flagged_data.sort_values(
            by="device_count",
            ascending=False
        )
    