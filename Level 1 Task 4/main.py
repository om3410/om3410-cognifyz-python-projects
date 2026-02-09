import streamlit as st

st.title("Basic Calculator")
st.markdown("---")

# Input fields for numbers
col1, col2 = st.columns(2)
with col1:
    num1 = st.number_input("Enter the first number", value=0.0)
with col2:
    num2 = st.number_input("Enter the second number", value=0.0)

# Select operator
operator = st.selectbox(
    "Choose an operation",
    ["+", "-", "*", "/", "%"],
    help="Select an arithmetic operation"
)

# Calculation logic
result = None
error = None

if st.button("Calculate"):
    try:
        if operator == "+":
            result = num1 + num2
        elif operator == "-":
            result = num1 - num2
        elif operator == "*":
            result = num1 * num2
        elif operator == "/":
            if num2 == 0:
                error = "Division by zero is not allowed!"
            else:
                result = num1 / num2
        elif operator == "%":
            result = num1 % num2
    except Exception as e:
        error = f"An error occurred: {e}"

# Display result or error
if error:
    st.error(f"{error}")
elif result is not None:
    st.success(f"Result: {result}")
    st.markdown(f"**{num1} {operator} {num2} = {result}**")

st.markdown("---")
st.caption("Level 1 - Task 4 | Python Development Internship | Cognifyz Technologies")