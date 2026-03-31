import streamlit as st

st.title("Division App")

try:
    num1 = float(st.text_input("Enter first number"))
    num2 = float(st.text_input("Enter second number"))

    if st.button("Divide"):
        result = num1 / num2
        st.success(f"Result: {result}")

except ValueError:
    st.error("Please enter valid numbers.")
except ZeroDivisionError:
    st.error("Cannot divide by zero.")