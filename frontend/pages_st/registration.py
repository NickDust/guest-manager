import streamlit as st
from api_client import ApiClient
import extra_streamlit_components as stx


class Registration:

    def run(self):
        if st.session_state["logged_in"]:
            st.header(f"You are already logged in {st.session_state["username"]}")
            if st.button(":red[Log out]"):
                st.session_state["cancel_token"] = True
                st.session_state["logged_in"] = False
                st.rerun()
        else:
            title = "Sign In"
            st.header(title)
            username = st.text_input("username")
            email = st.text_input("email")
            password = st.text_input("password", type="password")
            password2 = st.text_input("rewrite password", type="password")

            st.divider()
            if st.button("Sign In", icon=":material/rocket_launch:"):
                api = ApiClient()
                api.signin(username=username, email=email, pasw=password, pasw2= password2)
                st.success("Account created!")
                st.session_state["page"] == "Login"
                