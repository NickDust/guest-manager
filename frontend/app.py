import streamlit as st
from api_client import ApiClient
from pages_st.registration import Registration
from pages_st.login import LoginPage
from pages_st.add_guest import AddGuest
from pages_st.guest_list import GuestList
from pages_st.dashboard import Dashboard
import extra_streamlit_components as stx
from styles import load_css

cookie_manager = stx.CookieManager()
cookie_token = cookie_manager.get("auth_token")

if "username" not in st.session_state:
    st.session_state["username"] = ""

if "cancel_token" not in st.session_state:
    st.session_state["cancel_token"] = False

if "token" not in st.session_state:
    token = ApiClient()
    st.session_state["token"] = token

if "page" not in st.session_state:
    st.session_state["page"] = "Sign in"

if "logged_in" not in st.session_state:
    st.session_state["logged_in"] = False

if st.session_state["cancel_token"] == True:
    st.session_state["logged_in"] = False
    if cookie_token:
        cookie_manager.delete("auth_token")
    
if cookie_token and st.session_state["cancel_token"] == False:
    st.session_state["logged_in"] = True
    token = cookie_token.get("token")
    username = cookie_token.get("username")
    st.session_state["token"] = token
    st.session_state["username"] = username


class App:
    def __init__(self):
        st.set_page_config(page_title="Guest Manager", page_icon=":wine_glass:")
        st.markdown(load_css(),unsafe_allow_html=True)

        # st.write(st.session_state)
        st.title("Guest Manager")
        logo = st.sidebar.image("pages_st/logo/logo.png", width=200)
        title = st.sidebar.title("Navigation")

        #--SideBar Slider--
        values = st.sidebar.slider("How much i hate this place today?", min_value=0, max_value=100, key="hate")
        if values > 50 and values <= 70:
            st.sidebar.badge("Stress level too high!",color="yellow", icon="⚠️")
        elif values <= 50:
            st.sidebar.badge("accetable stress level!", color="green", icon="👌")
        elif values > 70 and values <100:
            st.sidebar.badge("ALERT!!", color="red", icon="⛈")
        else:
            st.sidebar.badge("IT'S OVER!!", color="violet", icon="☢️")
        if values == 88:
            st.sidebar.badge("Favourite number", color="green", icon="🌸")
        hate = st.session_state["hate"]

        #--SideBar Radio--
        if st.session_state["logged_in"] == False:
            st.session_state["page"] = st.sidebar.radio("Go to:", ["Sign in", "Login"], index=["Sign in", "Login"].index(st.session_state["page"]))
        else:
            st.session_state["page"] = st.sidebar.radio("Go to:", ["Sign in", "Login", "Dashboard","Add New Guest", "Guest List"], index=["Sign in", "Login", "Dashboard","Add New Guest", "Guest List"].index(st.session_state["page"]))

    def run(self):
        if st.session_state["page"] == "Sign in":
            Registration.run(self)
    
        elif st.session_state["page"] == "Login":
            LoginPage.run(self)
            if st.session_state["logged_in"] == True:
                api = ApiClient()
                user_cookie = {
                    "token": api.token,
                    "username": st.session_state["username"]
                }
                cookie_manager.set("auth_token", val=user_cookie, max_age=86400)
            
        if st.session_state["token"] and st.session_state["logged_in"] == True:
            if st.session_state["page"] == "Add New Guest":
                AddGuest.run(self)

            elif st.session_state["page"] == "Guest List":
                GuestList.run(self)

            elif st.session_state["page"] == "Dashboard":
                Dashboard.run(self)

if __name__ == "__main__":
    App().run()