import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

# 1. Set the Title
st.title("CSV Data Explorer")

# 2. File Upload Widget
uploaded_file = st.file_uploader("Choose a CSV file", type="csv")

if uploaded_file is not None:
    # 3. Read and Display Data
    df = pd.read_csv(uploaded_file)
    
    st.subheader("Data Preview")
    st.dataframe(df.head()) # Displays first 5 rows in an interactive table

    # 4. Filter for Numeric Columns
    numeric_columns = df.select_dtypes(include=['number']).columns.tolist()
    
    if numeric_columns:
        # 5. Column Selection for Charting
        selected_col = st.selectbox("Select a column to visualize:", numeric_columns)
        
        # 6. Generate and Display Chart
        st.subheader(f"Distribution of {selected_col}")
        fig, ax = plt.subplots()
        ax.hist(df[selected_col].dropna(), bins=20, color='skyblue', edgecolor='black')
        ax.set_xlabel(selected_col)
        ax.set_ylabel("Frequency")
        st.pyplot(fig)
    else:
        st.warning("No numeric columns found in this CSV.")
