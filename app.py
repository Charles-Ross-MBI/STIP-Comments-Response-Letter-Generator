import streamlit as st

# Set the title of the app
st.title("Basic Streamlit App")

# Sidebar for user input
st.sidebar.header("User Input")
user_name = st.sidebar.text_input("Enter your name", "Guest")

# Main content
st.write(f"Hello, {user_name}! Welcome to the Streamlit app.")

# Add a simple checkbox
if st.checkbox("Show more info"):
    st.write("Here is some more information...")

# Add a number input and display a calculation
number = st.number_input("Enter a number", min_value=0, max_value=100, value=10)
st.write(f"The square of {number} is {number ** 2}")

# Add a button
if st.button("Click me"):
    st.success("Button clicked!")

# File uploader
uploaded_file = st.file_uploader("Upload a file")
if uploaded_file is not None:
    st.write("File uploaded successfully!")
