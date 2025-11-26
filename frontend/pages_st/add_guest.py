import streamlit as st
from api_client import ApiClient


class AddGuest:
    def run(self):
        api = ApiClient()
        st.header("New Guest")
        f_name = st.text_input("First Name:", placeholder="Name")
        l_name = st.text_input("Last Name:", placeholder="Surname")
        email = st.text_input("Email:", placeholder="Email Address")
        phone = st.text_input("Phone Number", placeholder="Phone Number")
        special_r = st.text_input("Special Request", placeholder="Optional")
        is_regular = st.checkbox("Is a regular guest?")
        if st.button("Add", icon="📌"):
            print(special_r)
            api.add_guest(f_name=f_name, l_name=l_name, email=email, phone=phone,special_r=special_r, is_regular=is_regular)
            st.success("Guest added")
        