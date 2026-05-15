import streamlit as st
import pandas as pd

# Page title
st.title("AI Data Cleaning Assistant")

# Upload
upload_file = st.file_uploader(
    "Upload CSV File",
    type=['csv']
)

if upload_file is not None:

    # Read CSV
    df = pd.read_csv(upload_file)

    # Show dataset
    st.subheader("Dataset Preview")
    st.write(df)

    # Dataset shape
    st.subheader("Dataset Shape")

    rows, columns = df.shape

    st.write(f"Rows: {rows}")
    st.write(f"Columns: {columns}")

    # Missing values
    st.subheader("Missing Values")

    missing_values = df.isnull().sum()

    st.write(missing_values)

    # Duplicate rows
    st.subheader("Duplicate Rows")

    duplicate_count = df.duplicated().sum()

    st.write(
        f"Total Duplicate Rows: {duplicate_count}"
    )

    # Data types
    st.subheader("Column Data Types")

    st.write(df.dtypes)

    # ==================================
    # Handle Missing Values
    # ==================================
    st.subheader("Handle Missing Values")

    selected_column = st.selectbox(
        "Select Column",
        df.columns
    )

    method = st.selectbox(
        "Choose Method",
        ['Mean', 'Median', 'Mode']
    )

    if st.button(
        "Fill Missing Values"
    ):

        try:

            # Mean
            if method == "Mean":
                value = df[
                    selected_column
                ].mean()

                df[selected_column] = df[
                    selected_column
                ].fillna(value)

            # Median
            elif method == "Median":

                value = df[
                    selected_column
                ].median()

                df[selected_column] = df[
                    selected_column
                ].fillna(value)

            # Mode
            elif method == "Mode":

                value = df[
                    selected_column
                ].mode()[0]

                df[selected_column] = df[
                    selected_column
                ].fillna(value)

            st.success(
                f"Missing values filled using {method}"
            )

            # Updated dataset
            st.subheader("Updated Dataset")
            st.write(df)

        except Exception as e:

            st.error(
                f"Error: {e}"
            )