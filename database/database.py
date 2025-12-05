import psycopg2
import os
from dotenv import load_dotenv
load_dotenv()

class Database:
    def __init__(self):
        
        self.conn = psycopg2.connect(
                dbname="guest_manager",
                user= os.getenv("USER_DB"),
                password= os.getenv("PSW_DB"),
                host= os.getenv("HOST"))
        self.cur = self.conn.cursor()

    def create_hours(self):
        self.cur.execute("""CREATE TABLE IF NOT EXISTS hours(
                id SERIAL PRIMARY KEY,
                date VARCHAR (15),
                clock_in VARCHAR (10),
                clock_out VARCHAR (10),
                hours_worked VARCHAR(5),
                date_added TIMESTAMP DEFAULT CURRENT_TIMESTAMP)""")
        self.conn.commit()

    def save(self, date, clock_in, clock_out, hours_worked):
        self.cur.execute("""
            INSERT INTO hours(date,clock_in, clock_out, hours_worked)
            VALUES (%s, %s, %s, %s)""",(date, clock_in, clock_out, hours_worked))
        self.conn.commit()
    
    def get_hours(self):
        self.cur.execute("SELECT date, clock_in, clock_out, hours_worked FROM hours")
        data = self.cur.fetchall()
        if not data:
            return None
        data_to_send = []
        for row in data:
            data_to_send.append({
                "clock_in": row[1], 
                "clock_out": row[2],
                "hours_worked": row[3], 
                "date": row[0]
            })
        return data_to_send