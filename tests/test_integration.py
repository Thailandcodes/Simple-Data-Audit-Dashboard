from io import BytesIO

import pandas as pd
import pytest

from backend.services.handler import FileHandler
from conftest import UploadedFile


def test_load_utf8_csv_and_metadata():
    uploaded_file = UploadedFile(
        b"Asset Tag,User\nA100,Alex\nA101,Jordan\n",
        "inventory.csv",
    )

    handler = FileHandler(uploaded_file)
    dataframe = handler.load_file()

    assert dataframe.shape == (2, 2)
    assert handler.file_encoding == "utf-8"
    assert handler.get_columns() == ["Asset Tag", "User"]
    assert handler.get_shape() == (2, 2)
    assert handler.get_preview(1).iloc[0]["Asset Tag"] == "A100"


def test_load_cp1252_csv_tracks_detected_encoding():
    csv_text = "Asset Tag,User\nA100,Andr\xe9\n"
    uploaded_file = UploadedFile(csv_text.encode("cp1252"), "inventory.csv")

    handler = FileHandler(uploaded_file)
    dataframe = handler.load_file()

    assert dataframe.iloc[0]["User"] == "Andr\xe9"
    assert handler.file_encoding == "cp1252"


def test_load_excel_file():
    source_dataframe = pd.DataFrame(
        {
            "Asset Tag": ["A100", "A101"],
            "User": ["Alex", "Jordan"],
        }
    )
    buffer = BytesIO()
    source_dataframe.to_excel(buffer, index=False)
    uploaded_file = UploadedFile(buffer.getvalue(), "inventory.xlsx")

    handler = FileHandler(uploaded_file)
    loaded_dataframe = handler.load_file()

    pd.testing.assert_frame_equal(loaded_dataframe, source_dataframe)
    assert handler.file_encoding is None


def test_unsupported_file_type_raises_value_error():
    uploaded_file = UploadedFile(b"not a spreadsheet", "inventory.txt")

    with pytest.raises(ValueError, match="Unsupported file type"):
        FileHandler(uploaded_file).load_file()


@pytest.mark.parametrize("method_name", ["get_columns", "get_shape", "get_preview"])
def test_metadata_methods_require_a_loaded_file(method_name):
    handler = FileHandler(UploadedFile(b"", "inventory.csv"))

    with pytest.raises(ValueError, match="No file has been loaded yet"):
        getattr(handler, method_name)()
