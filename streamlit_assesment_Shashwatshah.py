import streamlit as st
import pandas as pd

st.set_page_config(page_title="CSV Standardizer", layout="wide")

if "step" not in st.session_state:
    st.session_state.step = 1

if "df" not in st.session_state:
    st.session_state.df = None

if "mapped_df" not in st.session_state:
    st.session_state.mapped_df = None

def next_step():
    st.session_state.step += 1

def prev_step():
    st.session_state.step -= 1

st.title("📊 CSV Standardization Tool")

steps = ["Upload", "Column Mapping", "Transformation", "Export"]
st.subheader(f"Step {st.session_state.step}: {steps[st.session_state.step-1]}")


@st.cache_data
def load_csv(file):
    return pd.read_csv(file)

if st.session_state.step == 1:
    file = st.file_uploader("Upload CSV", type=["csv"])

    if file:
        df = load_csv(file)
        st.session_state.df = df

        st.success("File uploaded successfully!")
        st.dataframe(df.head(100))

        st.button("Next ➡️", on_click=next_step)


elif st.session_state.step == 2:
    df = st.session_state.df

    required_fields = ["User_ID", "Transaction_Date", "Amount"]

    mapping = {}

    st.write("### Map your columns")

    for field in required_fields:
        mapping[field] = st.selectbox(
            f"Select column for {field}",
            df.columns,
            key=field
        )

    if st.button("Validate & Next"):
        mapped_df = pd.DataFrame()

        for key, col in mapping.items():
            mapped_df[key] = df[col]

        
        errors = []

        if not pd.api.types.is_numeric_dtype(mapped_df["Amount"]):
            errors.append("Amount must be numeric")

        try:
            pd.to_datetime(mapped_df["Transaction_Date"])
        except:
            errors.append("Invalid date format")

        if errors:
            for err in errors:
                st.error(err)
        else:
            st.session_state.mapped_df = mapped_df
            st.success("Validation Passed!")
            next_step()

    st.button("⬅️ Back", on_click=prev_step)


elif st.session_state.step == 3:
    df = st.session_state.mapped_df.copy()

    st.write("### Apply Transformations")

   
    if st.checkbox("Remove Duplicates"):
        key = st.selectbox("Select column for deduplication", df.columns)
        df = df.drop_duplicates(subset=[key])

   
    if st.checkbox("Handle Null Values"):
        method = st.selectbox("Method", ["Fill with value", "Mean"])

        if method == "Fill with value":
            fill_val = st.text_input("Enter value")
            df = df.fillna(fill_val)
        else:
            df = df.fillna(df.mean(numeric_only=True))

    
    if st.checkbox("Apply Scaling (Amount * Multiplier)"):
        multiplier = st.number_input("Enter multiplier", value=1.0)
        df["Adjusted_Amount"] = df["Amount"] * multiplier

    st.session_state.mapped_df = df

    st.write("### Preview (First 100 rows)")
    st.dataframe(df.head(100))

    col1, col2 = st.columns(2)

    with col1:
        st.button("⬅️ Back", on_click=prev_step)
    with col2:
        st.button("Next ➡️", on_click=next_step) 


elif st.session_state.step == 4:
    df = st.session_state.mapped_df 

    st.write("### Final Data Preview")
    st.dataframe(df.head(100))

    csv = df.to_csv(index=False).encode("utf-8")

    st.download_button(
        label="⬇️ Download CSV",
        data=csv,
        file_name="standardized.csv",
        mime="text/csv"
    )

    st.button("⬅️ Back", on_click=prev_step)