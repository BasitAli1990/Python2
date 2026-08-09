import pymysql as mq
#4 arguments, server name (localhost for same system),
#username -> root
#password -> ''
myobj = mq.connect(host="localhost",
                   user="root",
                   password=""
                )
cursorobj=myobj.cursor()

try:
    db="create database school"
    cursorobj.execute(db)
    print("Database created successfully")

except:
    print("Database error.")