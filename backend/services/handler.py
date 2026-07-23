# Initial File Handler Class used to load and process uploaded files in the Steamlit application. 
# It supports CSV and Excel files, providing methods to retrieve column names, shape, and a preview of the dataset.

import pandas as pd


class FileHandler:
    def __init__(self, uploaded_file):
        self.uploaded_file = uploaded_file
        self.dataframe = None
        self.file_encoding = None

    def load_file(self):
        file_name = self.uploaded_file.name.lower()

        if file_name.endswith(".csv"):
            self.dataframe = self.load_csv_file()

        elif file_name.endswith(".xlsx"):
            self.dataframe = pd.read_excel(self.uploaded_file)

        else:
            raise ValueError("Unsupported file type. Please upload a CSV or Excel file.")

        return self.dataframe

    def load_csv_file(self):
        encodings = [
            "utf-8",
            "utf-8-sig",
            "utf-16",
            "cp1252",
            "latin1"
        ] 
        # If you run into the error message, try adding your expected encoding type here to resolve the issue. Save and rerun program.
        # Also, if you load a file and it looks like gibberish, try adding your expected encoding type here to resolve the issue. Save and rerun program.

        for x in encodings:
            try:
                self.uploaded_file.seek(0)

                dataframe = pd.read_csv(
                    self.uploaded_file,
                    encoding= x
                )

                self.file_encoding = x

                return dataframe

            except UnicodeError:
                continue

        raise ValueError(
            "Could not read the CSV file. The file may use an unsupported text encoding."
        )

    def get_columns(self):
        if self.dataframe is None:
            raise ValueError("No file has been loaded yet.")

        return list(self.dataframe.columns)

    def get_shape(self):
        if self.dataframe is None:
            raise ValueError("No file has been loaded yet.")

        return self.dataframe.shape

    def get_preview(self, rows = 10):
        if self.dataframe is None:
            raise ValueError("No file has been loaded yet.")

        return self.dataframe.head(rows)
    