import streamlit as st
import pandas as pd

st.set_page_config(page_title="Dataset Analysis", layout="wide")
st.title("Dataset Analysis")

file = st.file_uploader("Upload your CSV file", type=["csv"])

if file is not None:
    df = pd.read_csv(file)

    # Calculate results
    rows, columns = df.shape
    null_count = df.isnull().sum().sum()
    duplicate_count = df.duplicated().sum()

    # Show counts at the top
    st.subheader("Dataset Overview")

    c1, c2, c3, c4 = st.columns(4)

    c1.metric("Rows", rows)
    c2.metric("Columns", columns)
    c3.metric("Null Values", null_count)
    c4.metric("Duplicate Rows", duplicate_count)

    # First 5 rows
    st.subheader("Head")
    st.dataframe(df.head(), use_container_width=True)

    # Last 5 rows
    st.subheader("Tail")
    st.dataframe(df.tail(), use_container_width=True)

    # Null count for each column
    st.subheader("Null Values by Column")
    null_table = df.isnull().sum().rename("Null Count")
    st.dataframe(null_table, use_container_width=True)

    # Duplicate rows
    st.subheader("Duplicate Rows")
    st.write("Total duplicates", duplicate_count)
    st.dataframe(df[df.duplicated()], use_container_width=True)

    # Data types
    st.subheader("Data Types")
    st.dataframe(df.dtypes.astype(str), use_container_width=True)

    # Statistical summary
    st.subheader("Statistical Summary")
    st.dataframe(df.describe(include="all"), use_container_width=True)

    # Null chart
    st.subheader("Null Values Chart")
    st.bar_chart(null_table)