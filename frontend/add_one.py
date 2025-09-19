import streamlit as st
import pandas as pd
from matplotlib.pyplot import title

st.title("Expense Management System")
expense_date = st.date_input("Enter Your Date:",2025,9,1)
if expense_date:
    st.write(f"Fetching Expenses for {expense_date}")

st.header("Streamlit Core Features..")
st.subheader("Text Elements")
st.text("This is a simple Text Element.")

# Data Display
st.subheader("Data Display")
st.write("Here is a simple Table:")
st.table({"column 1":[1,2,3],"column 2":[4,5,6]})
df = pd.DataFrame({"Date":["2025-09-01","2025-09-02","2025-09-03"],
                   "amount":[250,150,350]})
st.table(df)

# Charts
st.subheader("Charts")
st.line_chart([1,2,3,4])

# User Input
st.subheader("User Input")
value = st.slider("select a value:",0,100)
st.write(f"Selected Value: {value}")

# Interactive Modules...
st.title("Interactive Widgets Examples")

# checkbox
if st.checkbox("Show/Hide"):
    st.write("Checkbox is checked..")

# selectbox
option = st.selectbox("select a number:",[1,2,3,4,5])
st.write(f"You select {option}")

# mutiselect
options = st.multiselect("select Multiple Numbers",[1,2,3,4,5,6,7,8,9,10])
st.write(f"You selected {options}")




