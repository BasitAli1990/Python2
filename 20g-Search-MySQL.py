import pymysql as mq
#server and database connection
mysql = mq.connect(
    host="localhost",
    user="root",
    password="",
    database="school"
)
mycursor = mysql.cursor()

print("{:<15} {:<20} {:<20} {:<10}".format("Student Id", "Student Name", "Student Class", "Student Email"))

try:
    sql="select * from student"
    mycursor.execute(sql)
    sdata=mycursor.fetchall()

    for s in sdata:
        print("{:<15} {:<20} {:<20} {:<10}".format(s[0], s[1], s[2], s[3]))
except:
    print("Error")

#displaying only two columns
print("{:<15} {:<20} ".format("Student Id", "Student Email"))

try:
    sql="select st_id, st_name from student"
    mycursor.execute(sql)
    sdata=mycursor.fetchall()

    for s in sdata:
        print("{:<15} {:<20}".format(s[0], s[1]))
except:
    print("Error")

#for single row data
print("\n Single Row data")
try:
    sql = "select st_id, st_name from student"
    mycursor.execute(sql)
    sdata = mycursor.fetchone()
    print("{:<15} {:<20}".format(sdata[0], sdata[1]))
except:
    print("Error")

print("\n For particular condition")
try:
    name = input("Enter the student name:-")
    classname = input("Enter student class:-")
    #sql = "select * from student where st_name='"+name+"'"
    sql = "select * from student where st_name like '%"+name+"%' or st_class='"+classname+"'"
    mycursor.execute(sql)
    sdata = mycursor.fetchone()
    print("{:<15} {:<20}".format(sdata[0], sdata[1]))
except:
    print("Error")