import streamlit as st
from time import sleep


def main():
    st.title("Hello, Streamlit!")
    st.write("This is a simple Streamlit app.")
    with st.sidebar:
        with st.form("my_form"):
            st.header("Sidebar")
            age = st.slider("Select your age", 0, 100)
            present = st.selectbox("What is your present?", ["Laptop", "Smartphone", "Tablet"])
            st.form_submit_button("Submit")


    sleep(2)  # Simulate a delay for loading
    st.success(f"App loaded successfully. Your age is {age} and your present is {present}")


if __name__ == "__main__":
    main()
