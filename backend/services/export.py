import pandas as pd


# Data Exporter Class for converting pandas DataFrames and audit results
# into downloadable CSV files.
class DataExporter:
    def dataframe_to_csv(self, dataframe):
        csv_data = dataframe.to_csv(index=False)

        return csv_data.encode("utf-8-sig")

    def audit_results_to_dataframe(self, audit_results):
        rows = []

        for value in audit_results["matched"]:
            rows.append({
                "Category": "Matched",
                "Value": value
            })

        for value in audit_results["missing"]:
            rows.append({
                "Category": "Missing",
                "Value": value
            })

        for value in audit_results["unknown"]:
            rows.append({
                "Category": "Unknown",
                "Value": value
            })

        for value in audit_results["duplicate_scans"]:
            rows.append({
                "Category": "Duplicate Scan",
                "Value": value
            })

        return pd.DataFrame(rows)

    def audit_results_to_csv(self, audit_results):
        audit_dataframe = self.audit_results_to_dataframe(audit_results)
        csv_data = audit_dataframe.to_csv(index=False)

        return csv_data.encode("utf-8-sig")