import streamlit as st
from api_client import ApiClient
import pandas as pd


class GuestList:
    
    def run(self):
        st.header("Guest List")
        st.spinner("Fetching all the guests..")
        api = ApiClient()
        g_list = api.guest_list()
        df = pd.DataFrame(g_list)
        event = st.dataframe(df, width="content", selection_mode="single-row", key="table", on_select="rerun")

        try:
            row = event.selection["rows"][0]
            selected_id = df.iloc[row]["id"]
        except IndexError:
            return

        reviews = api.get_review(selected_id)
        if reviews:
            col1, col2 = st.columns(2)
            for i, review in enumerate(reviews):
                col1.caption(review["description"])
                col2.feedback(default=review["thumb"], key=f"get_review{i}")
                
        description = st.text_input("Leave a review:")
        thumb = st.feedback(options="thumbs", key="leave review")
        if st.button("Add Comment"):
            api.review(pk=selected_id, description=description, thumb=thumb)
        