import streamlit as st
import pandas as pd
import datetime

class Dashboard:
    def run(self):
        col1, col2 = st.columns(2)

        with col1:
            st.header(f"Come on, clock in {st.session_state["username"]}.")
            date = st.date_input("Date", value="today")
            clock_in = st.time_input("Clock in time", value=None)
            clock_out = st.time_input("Clock out time", value=None)
        with col2:
            st.header("This is how much you worked?!")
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

                    # DataFrame
                df = pd.DataFrame({
                    "Date": [date],
                    "Clock in": [clock_in.strftime("%H:%M")],
                    "Clock out": [clock_out.strftime("%H:%M")],
                    "Hours worked": [hours],
                    })

                st.dataframe(df, width=400)
            else:
                st.info("Select both times to calculate hours.")
            