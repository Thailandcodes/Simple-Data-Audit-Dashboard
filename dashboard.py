# General Info
# Purpose: This file controls the Streamlit user interface.
# Flow: Upload file, preview data, filter dataset, run audits, detect multiple devices, and export reports.
# Backend logic is handled by files inside backend/services.

import streamlit as st

from backend.services.handler import FileHandler
from backend.services.filter import DataFilter
from backend.services.audit import AuditSession
from backend.services.export import DataExporter


def run_dashboard():
    st.set_page_config(
        page_title="SDAD",
        layout="wide"
    )

    st.title("SDAD - Simple Data Audit Dashboard")

    st.write(
        "Upload a CSV or Excel file to begin filtering, auditing, and exporting your data."
    )

    uploaded_file = st.file_uploader(
        "Upload your file",
        type=["csv", "xlsx"]
    )

    if uploaded_file is not None:
        try:

            # File Handling
            handler = FileHandler(uploaded_file)
            df = handler.load_file()

            # Exporter and Filter Initialization
            exporter = DataExporter()
            data_filter = DataFilter(df)

            all_columns = handler.get_columns()

            row_filtered_df = df
            final_df = df

            st.success("File uploaded successfully.")

            overview_tab, filter_tab, audit_tab, multiple_devices_tab = st.tabs(
                ["Overview", "Filter", "Audit", "Multiple Devices"]
            )

            # Overview

            with overview_tab:
                st.subheader("Original Dataset Preview")
                st.dataframe(handler.get_preview())

                rows, columns = handler.get_shape()

                col1, col2 = st.columns(2)

                with col1:
                    st.metric("Total Rows", rows)

                with col2:
                    st.metric("Total Columns", columns)

                st.subheader("Column Titles")

                st.dataframe(
                    {"Column Titles": all_columns},
                    use_container_width=True
                )

            # Filter Dataset

            with filter_tab:
                st.subheader("Filter Dataset")

                selected_columns = st.multiselect(
                    "Select columns to display",
                    options=all_columns,
                    default=all_columns
                )

                filter_column = st.selectbox(
                    "Select a column to filter rows by",
                    options=["No row filter"] + all_columns
                )

                row_filtered_df = df

                if filter_column != "No row filter":
                    unique_values = data_filter.get_unique_values(filter_column)

                    selected_values = st.multiselect(
                        f"Select values from {filter_column}",
                        options=unique_values
                    )

                    row_filtered_df = data_filter.filter_by_value(
                        filter_column,
                        selected_values
                    )

                column_filter = DataFilter(row_filtered_df)
                final_df = column_filter.filter_columns(selected_columns)

                st.subheader("Filtered Dataset")
                st.dataframe(final_df)

                st.subheader("Filtered Dataset Info")

                filtered_col1, filtered_col2 = st.columns(2)

                with filtered_col1:
                    st.metric("Filtered Rows", final_df.shape[0])

                with filtered_col2:
                    st.metric("Filtered Columns", final_df.shape[1])

                st.subheader("Export Filtered Dataset")

                st.download_button(
                    label="Download Filtered Dataset as CSV",
                    data=exporter.dataframe_to_csv(final_df),
                    file_name="filtered_dataset.csv",
                    mime="text/csv"
                )

            # Audit Dataset

            with audit_tab:
                st.subheader("Audit Dataset")

                st.write(
                    "Choose a column to audit against, then paste or scan physical values below."
                )

                audit_column = st.selectbox(
                    "Select audit column",
                    options=all_columns
                )

                scanned_input = st.text_area(
                    "Enter scanned or physical values, one per line",
                    height=200,
                    placeholder="A123\nB456\nC789"
                )

                scanned_values = scanned_input.splitlines()

                ignore_case = st.checkbox(
                    "Ignore uppercase and lowercase differences",
                    value=True,
                    help="Treat TAG123 and tag123 as the same value."
                )

                ignored_prefix_input = st.text_input(
                    "Prefixes to ignore",
                    placeholder="Example: S",
                    help="Enter multiple prefixes separated by commas."
                )

                ignored_suffix_input = st.text_input(
                    "Suffixes to ignore",
                    placeholder="Example: -01, -OLD",
                    help="Enter multiple suffixes separated by commas."
                )

                ignored_prefixes = [
                    prefix.strip()
                    for prefix in ignored_prefix_input.split(",")
                    if prefix.strip()
                ]

                ignored_suffixes = [
                    suffix.strip()
                    for suffix in ignored_suffix_input.split(",")
                    if suffix.strip()
]


                if scanned_input:

                    audit_session = AuditSession(
                        dataframe=row_filtered_df,
                        audit_column=audit_column,
                        ignored_prefixes=ignored_prefixes,
                        ignored_suffixes=ignored_suffixes,
                        ignore_case=ignore_case
                    )
                    audit_results = audit_session.compare(scanned_values)

                    audit_col1, audit_col2, audit_col3, audit_col4 = st.columns(4)

                    with audit_col1:
                        st.metric("Expected", audit_results["expected_count"])

                    with audit_col2:
                        st.metric("Scanned", audit_results["scanned_count"])

                    with audit_col3:
                        st.metric("Matched", audit_results["matched_count"])

                    with audit_col4:
                        st.metric("Missing", audit_results["missing_count"])

                    audit_col5, audit_col6 = st.columns(2)

                    with audit_col5:
                        st.metric("Unknown", audit_results["unknown_count"])

                    with audit_col6:
                        st.metric("Duplicate Scans",audit_results["duplicate_scan_count"])

                    st.subheader("Audit Results")

                    result_tab1, result_tab2, result_tab3, result_tab4 = st.tabs(
                        ["Matched", "Missing", "Unknown", "Duplicate Scans"]
                    )
                    with result_tab1:
                        for audit in audit_results["matched"]:
                            st.write(audit + "\n")

                    with result_tab2:
                        for audit in audit_results["missing"]:
                            st.write(audit + "\n")

                    with result_tab3:
                        for audit in audit_results["unknown"]:
                            st.write(audit + "\n")

                    with result_tab4:
                        for audit in audit_results["duplicate_scans"]:
                            st.write(audit + "\n")

                    st.subheader("Export Audit Results")

                    st.download_button(
                        label="Download Audit Report as CSV",
                        data=exporter.audit_results_to_csv(audit_results),
                        file_name="audit_report.csv",
                        mime="text/csv"
                    )

            # Multiple Devices

            with multiple_devices_tab:
                st.subheader("Multiple Devices by User and Model Type")

                st.write(
                    "Use this to find users who have more than one device with the same model type."
                )

                multi_col1, multi_col2 = st.columns(2)

                with multi_col1:
                    user_column = st.selectbox(
                        "Select user column",
                        options=all_columns
                    )

                with multi_col2:
                    model_type_column = st.selectbox(
                        "Select model type column",
                        options=all_columns
                    )

                minimum_count = st.number_input(
                    "Minimum number of devices/items to flag",
                    min_value=2,
                    value=2
                )

                if st.button("Find Multiple Devices"):
                    category_audit = AuditSession(row_filtered_df, model_type_column)

                    flagged_users = category_audit.find_multiple_items_by_category(
                        user_column=user_column,
                        model_type_column=model_type_column,
                        minimum_count=minimum_count
                    )

                    if flagged_users.empty:
                        st.success(
                            "No users were found with multiple devices for the selected model type."
                        )

                    else:
                        st.warning("Users with multiple devices/items were found.")
                        st.dataframe(flagged_users)

                        st.download_button(
                            label="Download Multiple Devices Report as CSV",
                            data=exporter.dataframe_to_csv(flagged_users),
                            file_name="multiple_devices_report.csv",
                            mime="text/csv"
                        )

        except Exception as error:
            st.error(f"Something went wrong: {error}")