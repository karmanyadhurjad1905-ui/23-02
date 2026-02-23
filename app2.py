import streamlit as st

# 1. Use 'slider' for numbers, not 'title'
age = st.slider("Select your age", 1, 100)

# 2. The correct name is 'selectbox', not 'selectionbox'
city = st.selectbox("Select your city", ["Delhi", "Mumbai", "Nashik", "Pune"])

if st.button("Show Details"):
    st.write(f"Your age is {age} and you are from {city}")