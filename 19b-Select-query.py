import sqlite3
conn = sqlite3.connect('sqlite.db')
data = conn.execute("SELECT * FROM student")
print("STUDENT ID", "STUDENT NAME", "STUDENT CLASS", "STUDENT EMAIL")
for n in data:
    print(n[0],"  ",n[1],"  ",n[2],"  ", n[3])
st_name = input("Enter student name:-")
st_class = input("Enter student class:-")
#search exact name
#data = conn.execute("SELECT * FROM student where st_name='"+st_name+"'")
#Search similar letter like
# ana or logical operator can be used in SQL
data = conn.execute("SELECT * FROM student where st_name like '%"+st_name+"%' or st_class='"+st_class+"'")
for n in data:
    print(n[0],"  ",n[1],"  ",n[2],"  ", n[3])

conn.close()