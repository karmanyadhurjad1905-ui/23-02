import streamlit as st

st.markdown("""
<style>

        .stButton > button
        {
            background-color:green;
            color:white;
            border-radius:50%;
        
        }
          
</style>
  
""", unsafe_allow_html=True)

age = st.slider("Select your age", 1, 100)


city = st.selectbox("Select your city", ["Delhi", "Mumbai", "Nashik", "Pune"])

if st.button("Show Details"):
    st.write(f"Your age is {age} and you are from {city}")