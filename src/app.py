#### 📄 src/app.py
import streamlit as st
import pandas as pd

st.set_page_config(page_title="Brief Case", layout="wide")
st.title("📊 Brief Case Data Analysis")

# Path to dataset
DATA_PATH = "data/briefcase.csv"

try:
    df = pd.read_csv(DATA_PATH)
    st.success(f"Loaded {len(df)} rows from {DATA_PATH}")

    # Show first 20 rows
    st.subheader("Dataset Preview")
    st.dataframe(df.head(20))

    # Show basic info
    st.subheader("Dataset Summary")
    st.write(df.describe(include="all"))

    # Show numeric chart
    numeric = df.select_dtypes(include=["number"])
    if not numeric.empty:
        st.subheader("Numeric Column Trends (First 100 Rows)")
        st.line_chart(numeric.head(100))
    else:
        st.info("No numeric columns available for plotting.")
except Exception as e:
    st.error(f"Error loading dataset: {e}")
