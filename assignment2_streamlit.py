import streamlit as st
import pandas as pd
import numpy as np

# -------------------------------
# Task 1: Setup & Header
# -------------------------------
st.set_page_config(page_title="Travel & Investment Planner", layout="wide")

st.title("🌍 Travel & Investment Planner")
st.write("Welcome to the **Smart Planning Portal** ✈️💰. Plan your journey and manage your *investment strategy* easily!")

# Show success message only once
if "visited" not in st.session_state:
    st.success("✅ Welcome to the portal!")
    st.session_state.visited = True

# -------------------------------
# Task 2: Sidebar Inputs
# -------------------------------
st.sidebar.header("User Preferences")

user_level = st.sidebar.radio("Select User Level", ["Beginner", "Intermediate", "Advanced"])

continent = st.sidebar.selectbox(
    "Select Target Continent",
    ["Africa", "Asia", "Europe", "North America", "South America", "Australia"]
)

interests = st.sidebar.multiselect(
    "Select Interests",
    ["Tech", "Finance", "Travel", "Food"]
)

budget = st.sidebar.slider("Investment Budget", 0, 10000, 1000)

# Handle no interests selected
if len(interests) == 0:
    st.sidebar.warning("⚠️ Please select at least one interest.")

# -------------------------------
# Task 3: Date + Layout using columns
# -------------------------------
col1, col2 = st.columns(2)

with col1:
    start_date = st.date_input("📅 Project Start Date")

with col2:
    st.write("### 💸 Budget Overview")
    st.write(f"Total Budget: ₹{budget}")

# -------------------------------
# Mock Data Generation
# -------------------------------
np.random.seed(42)

data = pd.DataFrame({
    "Date": pd.date_range(start="2026-01-01", periods=20),
    "Category": np.random.choice(["Africa", "Asia", "Europe"], 20),
    "Amount": np.random.randint(100, 1000, 20),
    "Status": np.random.choice(["Completed", "Pending"], 20),
    "Growth": np.random.uniform(1.0, 10.0, 20)
})

# Filter based on continent
filtered_data = data[data["Category"] == continent]

st.subheader("📊 Financial Data")
st.dataframe(filtered_data, use_container_width=True)

# -------------------------------
# Task 5: Budget Warning
# -------------------------------
if budget == 0:
    st.warning("⚠️ Budget is set to 0. Please increase it for planning.")

# -------------------------------
# Task 4: Button Logic
# -------------------------------
name = st.text_input("Enter Your Name")

if st.button("🚀 Process Report"):

    if budget > 0:
        daily_budget = budget / 30
        st.write(f"💰 Daily Budget: ₹{daily_budget:.2f}")

    st.write(f"👤 User **{name}** wants to travel to **{continent}** starting **{start_date}**.")

    st.balloons()