import streamlit as st

st.title("FBLA - Q/A Interactive Game")

st.write("Welcome! Find parks near your ZIP code.")

zipcode = st.text_input("Enter your ZIP code:")

if st.button("Find Parks"):
    st.write("You entered:", zipcode)