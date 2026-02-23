# import streamlit as st 

# st.title("Ask me anything")

# Question =st.text_input("ask me anything ")

# st.button("send")
    
import streamlit as st

st.title("Ask me anything")

# 1. Store the user's input in a variable called 'question'
question = st.text_input("Type your question here:")

# 2. Use an 'if' statement to check if the button was clicked
if st.button("Send"):
    # 3. If clicked, show the message
    st.write(f"You asked: {question}")
    
    st.write(" your request is being processed ")