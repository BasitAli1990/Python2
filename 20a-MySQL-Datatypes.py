#INT, BIGINT, TEXT, VARCHAR, LONGTEXT, DATE, DATETIME,
#TIMESTAMP, TINYINT, YEAR
import pymysql as mq
conn=mq.connect(
    host="localhost",
    user="root",
    password="",
    database="school"
)
mysqlc = conn.cursor()
tc = """
    create table student(
        st_id INT PRIMARY KEY AUTO_INCREMENT,
        st_name VARCHAR(50),
        st_class VARCHAR(10),
        st_email VARCHAR(50)
        )"""
mysqlc.execute(tc)

#insert query in python