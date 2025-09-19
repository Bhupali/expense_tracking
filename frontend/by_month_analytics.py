import streamlit as st
from datetime import datetime
import requests
import pandas as pd

API_URL = "http://localhost:8000"

def by_month_analytics_tab():
    st.title("Expense Breakdown By Months")

    response = requests.get(f"{API_URL}/monthanalytics/")
    response = response.json()

    data = {
        "Total": [row["total"] for row in response],
        "Months": [row["months"] for row in response]
    }

    df = pd.DataFrame(data)
    df_sorted = df.sort_values(by="Months", ascending=True)

    st.bar_chart(data=df_sorted.set_index("Months"),width=0,height=0)
    # st.bar_chart(data=df_sorted.set_index("Category")["Percentage"], width=0, height=0)

    df_sorted["Total"] = df_sorted["Total"].map("{:.2f}".format)
    st.table(df_sorted)

