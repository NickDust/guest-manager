import streamlit as st
import pandas as pd
import datetime
import sys
sys.path.insert(0, "../database")
from database import Database

class Dashboard:
    def run(self):
        col1, col2 = st.columns(2)
        db = Database()

        with col1:
            st.header(f"Come on, clock in {st.session_state["username"]}.")
            date = st.date_input("Date", value="today")
            clock_in = st.time_input("Clock in time", value=None)
            clock_out = st.time_input("Clock out time", value=None)
        with col2:
            st.header("This is how much you worked?!")
            # DataFrame
            if db:
                db.create_hours()
                data = db.get_hours()
                if data:
                    df = pd.DataFrame(data)
                    st.dataframe(df, width=400)
            if clock_in and clock_out != None:
                dt_in = datetime.datetime.combine(date, clock_in)
                dt_out = datetime.datetime.combine(date, clock_out)

                    # If clock-out is past midnight
                if dt_out < dt_in:
                    dt_out += datetime.timedelta(days=1)

                    # Calculate duration
                worked = dt_out - dt_in
                hours = round(worked.total_seconds() / 3600, 2)

                st.success(f"You worked: **{hours} hours**")
            else:
                st.info("Select both times to calculate hours.")
        if st.button("Save"):
            db.save(date=date, clock_in=clock_in.strftime("%H:%M"), clock_out=clock_out.strftime("%H:%M"), hours_worked=hours)
            