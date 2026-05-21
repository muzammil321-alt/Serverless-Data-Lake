import streamlit as st
import pandas as pd
import os

# Dashboard Title
st.set_page_config(page_title="Serverless Data Lake Dashboard", layout="wide")
st.title("📊 Serverless Data Lake Analytics")
st.markdown("### Processed Sales Insights from HDFS")

# File path (Hamare workspace mein mapped folder)
data_path = "datasets/sales_data.csv"

if os.path.exists(data_path):
    try:
        # Nayi Smart Read Logic jo errors aur extra spaces ko handle karegi
        df = pd.read_csv(
            data_path, 
            sep=',', 
            on_bad_lines='skip', 
            skipinitialspace=True,
            engine='python'
        )
        
        # Magic Line: Column headers ke aage peeche se hidden spaces saaf karegi
        df.columns = df.columns.str.strip()
        
        # Side bar for filters
        city = st.sidebar.multiselect(
            "Select City:", 
            options=df["city"].unique(), 
            default=df["city"].unique()
        )
        
        # Data filtering based on selected cities
        df_selection = df.query("city == @city")

        # Top Metrics
        total_sales = int(df_selection["amount"].sum())
        total_transactions = df_selection.shape[0]

        left_column, right_column = st.columns(2)
        with left_column:
            st.subheader("Total Sales:")
            # Sales ko commas ke sath format karke dikhayega (e.g., 1,500,000)
            st.subheader(f"Rs. {total_sales:,}")
        with right_column:
            st.subheader("Total Transactions:")
            st.subheader(f"{total_transactions:,}")

        st.markdown("---")

        # Bar Chart
        st.subheader("Sales by City")
        sales_by_city = df_selection.groupby(by=["city"]).sum()[["amount"]].sort_values(by="amount")
        st.bar_chart(sales_by_city)

        # Data Table
        st.subheader("Raw Data View")
        st.dataframe(df_selection)

    except Exception as e:
        # Agar mazeed koi file format ka issue hua toh dashboard crash hone ke bajaye error dikhayega
        st.error(f"Error reading the data: {e}")
        st.warning("Data generate ho raha hoga ya file corrupt ho sakti hai. Kripya `python generate_data.py` dubara chalayein.")
else:
    st.error("Data file not found! Make sure the data generation process is completed.")
    st.error("Data file not found! Make sure the data generation process is completed.")