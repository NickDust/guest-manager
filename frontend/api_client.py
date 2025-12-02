import requests as r
import streamlit as st


BASE_URL = "http://127.0.0.1:8000/api/"

class ApiClient:
    
    def __init__(self):
        self.token = st.session_state.get("token", None)
    
    def set_token(self, token):
        """
        Set automatically the auth Token for streamlit in a session state
        
        """
        self.token = token
        st.session_state["token"] = token
        

    def auth_headers(self):
        """
        Return the headers for the Django REST API
        
        :param self: Token
        """
        headers = {"Authorization": f"Token {self.token}"}
        return headers
    
    def signin(self, username, email, pasw, pasw2):
        
        """
        Register the new user via Django REST API and send you back an auth token.
        
        Args:
        username (str): New username 
        email(str): Your email
        pasw(str): password
        pasw2(str): confirm password

        Returns:
            dict: Username and token
        """
        url = f"{BASE_URL}registration/"
        data = {"username": username,
                "email": email,
                "password":pasw,
                "password2":pasw2}
        response = r.post(url, data)
        return response.json()
    
    def login(self, username, pasw):
        """
        Authenticate the user via Django REST and set the auth token

        Args:
            username (str): existing username
            pasw (str): password

        Returns:
            dict: return your token
        """
        url = f"{BASE_URL}login/"
        data = {"username": username,
                "password": pasw}
        response = r.post(url, data)
        if response.status_code != 200:
            return False
        responsed_data = response.json()
        self.set_token(responsed_data["token"])
        st.session_state["username"] = username
        return responsed_data
    
    def add_guest(self, f_name, l_name, email, phone, special_r=None, is_regular=False):
        """
        Add a new guest

        Args:
            f_name (str): first name
            l_name (str): last name
            email (str): unique email
            phone (str): phone number
            special_r (str, optional): if the guest has some request. Defaults to None.
            is_regular (bool, optional): if the guest is a regulare set to false if new guest. Defaults to False.

        Returns:
            dict: status 200 and confirmation
        """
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
        """
        A simple list of existing guests

        Returns:
            dict: guest list
        """
        url = f"{BASE_URL}guest-list/"
        response = r.get(url, headers=self.auth_headers())
        return response.json()
    
    def review(self, pk, thumb, description=None):
        """
        Add a review for your guest (Don't show them :))

        Args:
            pk (int): guest id
            thumb (bool): True if is a positive review, false if is not.
            description (str, optional): review text. Defaults to None.

        Returns:
            dict: status 201 if created
        """
        url = f"{BASE_URL}guest/{pk}/review/"
        
        data = {
            "thumb":thumb,
            "description": description
        }
        response = r.post(url=url,data=data, headers=self.auth_headers() )
        return response.json()

    def get_review(self, pk):
        """
        get the reviews

        Args:
            pk (int): guest id

        Returns:
            dict: all the reviews if exist
        """
        url = f"{BASE_URL}guest/{pk}/review/"
        response = r.get(url=url, headers=self.auth_headers())
        return response.json()
