import pymysql as mq
mysql=mq.connect(host="localhost",
                 user="root",
                 password="",
                 database="school")
cursorobj = mysql.cursor()
st_id = input("Input student id: ")
sql = "DELETE from student where st_id=%s"
try:
    cursorobj.execute(sql,st_id)
    mysql.commit()
    print("Student DELETED")
except:
    print("Error")