import streamlit as st

st.title("Basic Form")

firstname =st.text_input("Enter your first name")
lastname =st.text_input("Enter your last name ")
age =st.number_input("Please enter your age")
email =st.text_input("Please enter your email")
city =st.selectbox("enter your city",[ "Nashik" , "Pune" , "Mumbai"])

if st.button("submit"):
    st.write(f"Your name is {firstname}{lastname},you are {age} years old and your email is {email}and you live in {city}")
    
    