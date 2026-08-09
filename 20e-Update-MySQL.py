import pymysql as mq
mysql = mq.connect(host="localhost",
                   user="root",
                   password="",
                   database="school")
cursorobj = mysql.cursor()
st_id = input("Enter student id:-")
st_name = input("Enter the student name:-")
st_class = input("Enter Student class:-")
st_email = input("Enter the Email:-")
sql = "UPDATE student set st_name=%s,st_class=%s,st_email=%s where st_id=%s"
data = (st_name,st_class,st_email,st_id)

try:
    cursorobj.execute(sql,data)
    mysql.commit()
    print("Data updated")
except:
    print("Error..")