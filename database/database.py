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

    # def create_cache(self):
    #     self.cur.execute("""CREATE TABLE IF NOT EXISTS cache(
    #             id SERIAL PRIMARY KEY,
    #             VARCHAR (80),
    #             description TEXT,
    #             url TEXT,
    #             date_added TIMESTAMP DEFAULT CURRENT_TIMESTAMP)""")
    #     self.conn.commit()