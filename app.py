import streamlit as st
import json
import pandas as pd

st.title("Bus Charging Scheduler")

scenario_file = st.selectbox(
    "Select Scenario",
    [
        "scenario1.json",
        "scenario2.json",
        "scenario3.json",
        "scenario4.json",
        "scenario5.json"
    ]
)

with open(f"scenarios/{scenario_file}", "r") as file:
    data = json.load(file)

st.subheader("Scenario Data")

df = pd.DataFrame(data["buses"])

st.dataframe(df)