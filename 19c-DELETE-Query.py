import sqlite3
conn = sqlite3.connect("sqlite.db")
st_id = input("Enter the st_id:-")
conn.execute("DELETE FROM student where st_id="+st_id)
# cursor = conn.cursor()
# cursor.execute("DELETE FROM student")
conn.commit()
conn.close()