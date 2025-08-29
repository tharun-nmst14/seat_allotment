import streamlit as st
import pandas as pd

# Load the data
@st.cache_data
def load_data():
    df = pd.read_csv("Result.csv")
    # Ensure UniqueID is a string and strip spaces
    df["UniqueID"] = df["UniqueID"].astype(str).str.strip()
    return df

data = load_data()

st.title("Check Your Result")

# Input Unique ID
unique_id = st.text_input("Enter your Unique ID:").strip()  # remove extra spaces

if st.button("Get Result"):
    if unique_id:
        # Filter the dataframe
        result = data[data["UniqueID"] == unique_id]
        if not result.empty:
            st.success("Result Found!")
            st.dataframe(result)
        else:
            st.error("No result found for this Unique ID. Please check the ID again.")
    else:
        st.warning("Please enter a Unique ID.")

