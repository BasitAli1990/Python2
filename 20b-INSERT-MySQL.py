import pymysql as mq
mysql = mq.connect(host="localhost",user="root",password="",database="school")
mycursor=mysql.cursor()
try:
    #st_id,st_name,st_class,st_email
    ins="INSERT INTO student(st_name,st_class,st_email) values(%s,%s,%s)"
    t=("Ahmad",'12th','ahmad@gmail.com')
    #t = [("raj", '10th', 'raj@gmail.com'),("testing", '10th', 'testing@gmail.com')]
    mycursor.execute(ins,t)
    #mycursor.executemany(ins,t)
    mysql.commit()
    print("Insert data")
except:
    print("Error")