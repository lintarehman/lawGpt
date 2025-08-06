

import streamlit as st
import requests
import os

API_BASE_URL = os.getenv("API_BASE_URL", "http://localhost:8000")

def show_home():
    st.title("🔐 LawGPT Login / Register")

    tab1, tab2 = st.tabs(["Login", "Register"])

    with tab1:
        st.subheader("Login to your account")
        login_email = st.text_input("Email", key="login_email")
        login_password = st.text_input("Password", type="password", key="login_password")

        if st.button("Login"):
            try:
                response = requests.post(f"{API_BASE_URL}/login", json={
                    "email": login_email,
                    "password": login_password
                })

                if response.status_code == 200:
                    user_data = response.json()
                    user_id = user_data.get("user_id")
                    if user_id:
                        st.session_state["user_id"] = user_id
                        st.session_state["logged_in"] = True
                        st.success("Login successful!")
                        st.rerun()
                    else:
                        st.error("Login failed. 'user_id' not returned by API.")
                else:
                    st.error("Login failed. Check your email and password.")
            except Exception as e:
                st.error(f"Error during login: {str(e)}")

    with tab2:
        st.subheader("Register a new account")
        register_email = st.text_input("Email", key="register_email")
        register_password = st.text_input("Password", type="password", key="register_password")

        if st.button("Register"):
            try:
                response = requests.post(f"{API_BASE_URL}/register", json={
                    "email": register_email,
                    "password": register_password
                })

                if response.status_code == 200:
                    st.success("Registration successful! Please login now.")
                else:
                    st.error("Registration failed. Email might already be used.")
            except Exception as e:
                st.error(f"Error during registration: {str(e)}")
