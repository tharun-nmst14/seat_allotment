import streamlit as st
import pandas as pd

# ------------------------------
# Load the data
# ------------------------------
@st.cache_data
def load_data():
    try:
        df = pd.read_csv("Result.csv")
        df["UniqueID"] = df["UniqueID"].astype(str).str.strip().str.upper()
        return df
    except FileNotFoundError:
        st.error("❌ Result.csv file not found. Please upload the file.")
        return pd.DataFrame()

data = load_data()

# ------------------------------
# App Title & Description
# ------------------------------
st.set_page_config(page_title="Student Result Checker", page_icon="📊", layout="centered")


st.title("📊 Student Result Portal")
st.markdown(
    """
    Welcome to the **Result Checker** 🎓  
    Enter your **Unique ID** below to check your results.  
    """
)

# ------------------------------
# Input Section
# ------------------------------
unique_id = st.text_input("🔑 Enter your Unique ID").strip().upper()

# ------------------------------
# Result Section
# ------------------------------
if st.button("Check Result", type="primary"):
    if unique_id:
        result = data[data["UniqueID"] == unique_id]
        
        if not result.empty:
            st.success("✅ Result Found!")
            
            # Display results in a nice table
            st.subheader("📌 Your Result Details")
            st.dataframe(result, use_container_width=True)

            # Show some interactive highlights (if columns exist)
            if "Marks" in result.columns:
                marks = int(result["Marks"].iloc[0])
                st.progress(marks/100)  # progress bar assuming marks out of 100

                if marks >= 75:
                    st.success("🎉 Excellent Performance!")
                elif marks >= 50:
                    st.info("🙂 Good. Keep improving!")
                else:
                    st.warning("⚠️ Needs Improvement.")
            
            # Option to download result
            csv = result.to_csv(index=False).encode("utf-8")
            st.download_button(
                label="📥 Download Your Result (CSV)",
                data=csv,
                file_name=f"Result_{unique_id}.csv",
                mime="text/csv",
            )
        else:
            st.error("❌ No result found for this Unique ID. Please check again.")
    else:
        st.warning("⚠️ Please enter a Unique ID.")
