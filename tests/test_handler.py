import pandas as pd
import pytest

from backend.services.filter import DataFilter


def test_filter_columns_returns_only_selected_columns(inventory_dataframe):
    result = DataFilter(inventory_dataframe).filter_columns(
        ["Asset Tag", "Location"]
    )

    assert list(result.columns) == ["Asset Tag", "Location"]
    assert len(result) == len(inventory_dataframe)


def test_filter_columns_with_empty_selection_returns_original_dataframe(
    inventory_dataframe,
):
    result = DataFilter(inventory_dataframe).filter_columns([])

    assert result is inventory_dataframe


def test_get_unique_values_sorts_and_removes_missing_values():
    dataframe = pd.DataFrame(
        {"Location": ["Southfield", None, "Atlanta", "Southfield"]}
    )

    result = DataFilter(dataframe).get_unique_values("Location")

    assert result == ["Atlanta", "Southfield"]


def test_filter_by_value_returns_matching_rows(inventory_dataframe):
    result = DataFilter(inventory_dataframe).filter_by_value(
        "Location", ["Southfield"]
    )

    assert len(result) == 3
    assert set(result["Location"]) == {"Southfield"}


def test_filter_by_value_with_empty_selection_returns_original_dataframe(
    inventory_dataframe,
):
    result = DataFilter(inventory_dataframe).filter_by_value("Location", [])

    assert result is inventory_dataframe


@pytest.mark.parametrize("method_name", ["get_unique_values", "filter_by_value"])
def test_invalid_filter_column_raises_value_error(
    inventory_dataframe,
    method_name,
):
    data_filter = DataFilter(inventory_dataframe)

    with pytest.raises(ValueError, match="is not a valid column"):
        if method_name == "get_unique_values":
            data_filter.get_unique_values("Missing Column")
        else:
            data_filter.filter_by_value("Missing Column", ["Value"])
