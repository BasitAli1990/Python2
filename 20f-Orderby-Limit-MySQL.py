import pymysql as mq
mysql = mq.connect(
    host="localhost",
    user="root",
    password="",
    database="school"
)
mycursor=mysql.cursor()

print("{:<15} {:<20} {:<20} {:<20}".format("Student Id", "Student Name", "Student Class", "Student Email"))
try:
    sql="Select * from student order by st_id ASC LIMIT 0,2"
    mycursor.execute(sql)
    sdata=mycursor.fetchall()
    for s in sdata:
        print("{:<15} {:<20} {:<20} {:<20}".format(s[0],s[1],s[2],s[3]))
except:
    print("Error...")