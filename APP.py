import streamlit as st

st.title("🌡️ Celsius to Fahrenheit Converter")

# Input from the user
celsius = st.number_input("Enter the temperature in Celsius:", value=0.0)

# Convert when button is clicked
if st.button("Convert"):
    fahrenheit = (celsius * 9/5) + 32
    st.success(f"The temperature in Fahrenheit is: {fahrenheit:.2f} °F")