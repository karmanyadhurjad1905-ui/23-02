import streamlit as st

st.title("Basic Calculator")

num1 =st.number_input("Enter first number")
num2 =st.number_input("Enter second number")



Operation =st.selectbox("select operation:",["Add" ,"Sub","Mul","Div"])

if st.button("Calculate"):
    if Operation == "Add":
        st.write(num1+num2)
        
    elif Operation == "Sub":
        st.write(num1-num2)
        
    elif Operation == "Mul":
        st.write(num1*num2)
        
    elif Operation == "Div":
        if num2 != 0:
            st.write(num1/num2)
            
        else:
            st.write("division by zero not allowed")
        
    else:
        st.write("invalid operation selected")
        
        
# try to convert the float type into int using format later 