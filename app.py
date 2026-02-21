import streamlit as st
import pandas as pd
st.title("Student Marks Analyzer")
name=st.text_input("Enter Student Name")
marks=st.number_input("Enter Student Marks",min_value=0,max_value=100)
if st.button("Check Result"):
    if marks >=40:
        st.success(f"{name} has passed!!!")
    else:
        st.error(f"{name} has failed!!!")

data= pd.DataFrame({
    "Marks":[marks]


})

st.subheader("Marks Visualization")
st.bar_chart(data)