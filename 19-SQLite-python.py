#SQLite is lightweight database
# file will be in .db extension
#connect
import sqlite3
conn = sqlite3.connect("sqlite.db") #make file with sqlite
conn.execute('''
            Create table student(
                st_id INTEGER PRIMARY KEY AUTOINCREMENT,
                st_name VARCHAR(50),
                st_class VARCHAR(10),
                st_email VARCHAR(30)
            )
        ''')
conn.close()
#Python-DB Browser for SQLite (installation)
