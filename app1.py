import streamlit as st
from calculator import add_numbers

st.title("Simple Calculator")

a = st.number_input("Enter first number")
b = st.number_input("Enter second number")

if st.button("Add"):
    result = add_numbers(a, b)
    st.success("Result: " + str(result))