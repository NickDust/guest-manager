import streamlit as st
from api_client import ApiClient

class LoginPage:
    
    def run(self):
        if st.session_state["logged_in"] == False:
            st.header("Login")
            username = st.text_input("username", placeholder="Your username")
            pasw = st.text_input("Password", type="password")

            if st.button("Login"):
                api = ApiClient()
                login = api.login(username=username, pasw=pasw)
                if login == False:
                    st.error("incorrect username or password")
                    return
                st.session_state["logged_in"] = True
                st.session_state["cancel_token"] = False
                st.success("Logged in!")    
                if not st.session_state["logged_in"]:
                    st.error("Invalid credential")
                if st.session_state["logged_in"]:
                    st.session_state["page"] == "dashboard"
        else:
            st.header(f"Welcome {st.session_state["username"]}")
            if st.button(":red[Log out]"):
                st.session_state["cancel_token"] = True
                st.session_state["logged_in"] = False
                st.rerun()