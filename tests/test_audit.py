from io import BytesIO

import pandas as pd
import pytest


class UploadedFile(BytesIO):
    """Minimal in-memory replacement for Streamlit's uploaded file object."""

    def __init__(self, data: bytes, name: str):
        super().__init__(data)
        self.name = name


@pytest.fixture
def inventory_dataframe() -> pd.DataFrame:
    return pd.DataFrame(
        {
            "Asset Tag": ["A100", "A101", "A102", "A103"],
            "User": ["Alex", "Alex", "Jordan", "Morgan"],
            "Model Type": ["Laptop", "Laptop", "Monitor", "Laptop"],
            "Location": ["Southfield", "Southfield", "Atlanta", "Southfield"],
        }
    )
