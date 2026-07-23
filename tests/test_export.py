import numpy as np
import pandas as pd
import pytest

from backend.services.audit import AuditSession


def test_get_expected_values_normalizes_and_removes_nan():
    dataframe = pd.DataFrame(
        {"Asset Tag": [" A100 ", "A101", None, np.nan]}
    )

    result = AuditSession(dataframe, "Asset Tag").get_expected_values()

    assert result == ["A100", "A101"]


def test_clean_scanned_values_strips_whitespace_and_removes_empty_values():
    session = AuditSession(pd.DataFrame({"Asset Tag": []}), "Asset Tag")

    result = session.clean_scanned_values([" A100 ", "", "   ", "A101"])

    assert result == ["A100", "A101"]


def test_compare_returns_all_audit_categories():
    dataframe = pd.DataFrame(
        {"Asset Tag": [" A100 ", "A101", "A102", None]}
    )
    session = AuditSession(dataframe, "Asset Tag")

    result = session.compare(["A100", "A101", "A101", "X999", " "])

    assert result == {
        "expected_count": 3,
        "scanned_count": 4,
        "matched_count": 2,
        "missing_count": 1,
        "unknown_count": 1,
        "duplicate_scan_count": 1,
        "matched": ["A100", "A101"],
        "missing": ["A102"],
        "unknown": ["X999"],
        "duplicate_scans": ["A101"],
    }


def test_invalid_audit_column_raises_value_error(inventory_dataframe):
    session = AuditSession(inventory_dataframe, "Missing Column")

    with pytest.raises(ValueError, match="is not a valid column"):
        session.get_expected_values()


def test_find_multiple_items_by_category_flags_repeated_assignments():
    dataframe = pd.DataFrame(
        {
            "User": ["Alex", "Alex", "Alex", "Jordan", "", np.nan],
            "Model Type": [
                "Laptop",
                "Laptop",
                "Monitor",
                "Laptop",
                "Laptop",
                "Laptop",
            ],
        }
    )
    session = AuditSession(dataframe, "Model Type")

    result = session.find_multiple_items_by_category(
        user_column="User",
        model_type_column="Model Type",
        minimum_count=2,
    )

    assert result.to_dict("records") == [
        {"User": "Alex", "Model Type": "Laptop", "device_count": 2}
    ]


@pytest.mark.parametrize("user_column,model_column", [
    ("Missing User", "Model Type"),
    ("User", "Missing Model"),
])
def test_find_multiple_items_validates_columns(
    inventory_dataframe,
    user_column,
    model_column,
):
    session = AuditSession(inventory_dataframe, "Asset Tag")

    with pytest.raises(ValueError, match="is not a valid"):
        session.find_multiple_items_by_category(
            user_column=user_column,
            model_type_column=model_column,
        )
