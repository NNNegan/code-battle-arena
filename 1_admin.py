import streamlit as st
import os
import json

def show_admin_page():
    st.title("🏆 Admin Panel - Set Challenge")

    # Ensure data folder exists
    os.makedirs("data", exist_ok=True)

    question = st.text_area("Enter Challenge Question:")
    input_value = st.text_input("Enter Example Input:")
    expected_output = st.text_input("Enter Expected Output:")

    if st.button("💾 Save Challenge"):
        if question and input_value and expected_output:
            challenge = {
                "question": question,
                "input": input_value,
                "expected": expected_output
            }
            with open("datachallenge.json", "w") as f:
                json.dump(challenge, f)
            st.success("✅ Challenge saved successfully!")
        else:
            st.warning("⚠️ Please fill all fields before saving.")

    st.divider()
    st.subheader("📢 Start Competition")
    comp_name = st.text_input("Competition Name:")
    problem_statement = st.text_area("Problem Statement:")
    deadline = st.date_input("Competition Deadline:")

    if st.button("🚀 Start Competition"):
        if comp_name and problem_statement:
            st.success(f"✅ Competition '{comp_name}' has been started successfully!")
        else:
            st.error("⚠️ Please fill in all details before starting.")
