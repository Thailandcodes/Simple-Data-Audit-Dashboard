import pandas as pd

from backend.services.export import DataExporter


def sample_audit_results():
    return {
        "matched": ["A100"],
        "missing": ["A101"],
        "unknown": ["X999"],
        "duplicate_scans": ["A100"],
    }


def test_dataframe_to_csv_returns_utf8_sig_bytes():
    dataframe = pd.DataFrame(
        {"Asset Tag": ["A100"], "User": ["André"]}
    )

    result = DataExporter().dataframe_to_csv(dataframe)

    assert isinstance(result, bytes)
    assert result.startswith(b"\xef\xbb\xbf")

    decoded = result.decode("utf-8-sig")

    assert decoded.splitlines() == [
        "Asset Tag,User",
        "A100,André",
    ]


def test_audit_results_to_dataframe_creates_expected_rows():
    result = DataExporter().audit_results_to_dataframe(sample_audit_results())

    assert result.to_dict("records") == [
        {"Category": "Matched", "Value": "A100"},
        {"Category": "Missing", "Value": "A101"},
        {"Category": "Unknown", "Value": "X999"},
        {"Category": "Duplicate Scan", "Value": "A100"},
    ]


def test_audit_results_to_csv_returns_downloadable_bytes():
    result = DataExporter().audit_results_to_csv(
        sample_audit_results()
    )

    decoded = result.decode("utf-8-sig")
    lines = decoded.splitlines()

    assert lines[0] == "Category,Value"
    assert "Matched,A100" in lines
    assert "Missing,A101" in lines
    assert "Unknown,X999" in lines
    assert "Duplicate Scan,A100" in lines