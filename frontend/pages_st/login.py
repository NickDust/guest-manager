import streamlit as st
from api_client import ApiClient

class LoginPage:
    
    def run(self):
        st.header("Login")
        username = st.text_input("username", placeholder="Your username")
        pasw = st.text_input("Password", type="password")

        if st.button("Login"):
            api = ApiClient()
            api.login(username=username, pasw=pasw)
            st.session_state["logged_in"] = True
            st.success("Logged in!")    
            if not st.session_state["logged_in"]:
                st.error("Invalid credential")
            if st.session_state["logged_in"]:
                st.session_state["page"] == "dashboard"