# Data Filter Class for filtering and manipulating pandas DataFrames

# Column filtering
# Row-value filtering
# Resetting/no-filter behavior

class DataFilter:
    def __init__(self, dataframe):
        self.dataframe = dataframe

    # Will only return the selected columns from the dataframe. 
    # If no columns are selected, it will return the entire dataframe.
    def filter_columns(self, selected_columns):
        if selected_columns:
            return self.dataframe[selected_columns]

        return self.dataframe

    # Helps the user identify the unique values in a column regardless of the amount of values or the column names and values in that particulat datasset.
    # This helps keep the whole program dynamic and compatabe with any dataset.
    def get_unique_values(self, column_name):
        if column_name not in self.dataframe.columns:
            raise ValueError(f"{column_name} is not a valid column.")

        values = self.dataframe[column_name].dropna().unique()

        return sorted(values)
    
    # Combines the unique value identification and the filtering of rows based on the selected values in a column.
    # If no values are selected, it will return the entire dataframe when called.
    def filter_by_value(self, column_name, selected_values):
        if column_name not in self.dataframe.columns:
            raise ValueError(f"{column_name} is not a valid column.")

        if selected_values:
            return self.dataframe[
                self.dataframe[column_name].isin(selected_values)
            ]

        return self.dataframe
    