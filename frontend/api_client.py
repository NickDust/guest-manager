import requests as r
import streamlit as st


BASE_URL = "http://127.0.0.1:8000/api/"

class ApiClient:
    
    def __init__(self):
        self.token = st.session_state.get("token", None)
    
    def set_token(self, token):
        self.token = token
        st.session_state["token"] = token
        

    def auth_headers(self):
        headers = {"Authorization": f"Token {self.token}"}
        return headers
    
    def signin(self, username, email, pasw, pasw2):
        url = f"{BASE_URL}registration/"
        data = {"username": username,
                "email": email,
                "password":pasw,
                "password2":pasw2}
        response = r.post(url, data)
        return response.json()
    
    def login(self, username, pasw):
        url = f"{BASE_URL}login/"
        data = {"username": username,
                "password": pasw}
        response = r.post(url, data)
        responsed_data = response.json()
        self.set_token(responsed_data["token"])
        return responsed_data
    
    def add_guest(self, f_name, l_name, email, phone, special_r=None, is_regular=False):
        url= f"{BASE_URL}new-guest/"
        
        data = {"first_name": f_name,
                "last_name": l_name,
                "email": email,
                "phone": phone,
                "special_request": special_r,
                "is_regular": is_regular}
        
        response = r.post(url, data, headers=self.auth_headers())
        print(data)
        return response.json()
    
    def guest_list(self):
        url = f"{BASE_URL}guest-list/"
        response = r.get(url, headers=self.auth_headers())
        return response.json()
    
    def review(self, pk, thumb, description=None):
        url = f"{BASE_URL}guest/{pk}/review/"
        
        data = {
            "thumb":thumb,
            "description": description
        }
        response = r.post(url=url,data=data, headers=self.auth_headers() )
        return response.json()

    def get_review(self, pk):
        url = f"{BASE_URL}guest/{pk}/review/"
        response = r.get(url=url, headers=self.auth_headers())
        return response.json()
