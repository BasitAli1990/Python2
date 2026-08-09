import pymysql as mq
mysql = mq.connect(host="localhost",
                   user="root",
                   password="",
                   database="school"
                   )
mycursor=mysql.cursor()
print("{:<15} {:<20}".format("State Id", "State Name"))
try:
    sql="select state_id,state_name from state where state_id between 2 and 5"
    mycursor.execute(sql)
    sdata=mycursor.fetchall()
    for s in sdata:
        print("{:<15} {:<20}".format(s[0], s[1]))
except:
    print("Error..")

#Betweeen should work on number and date range
#MIN and MAX
print("{:<15} ".format(s[0]))
try:
    sql="select min(order_amount) from orders"
    mycursor.execute(sql)
    sdata=mycursor.fetchall()
    for s in sdata:
        print("{:<15}".format(s[0]))
except:
    print("Error..")

#Distinct keyword is used to avoid repeatation
#Group by
print("{:<15} {:<15}".format("Emp Count", "Emp DName"))
try:
    sql="Select count(*), dname from emp group by dname"
    mycursor.execute(sql)
    sdata=mycursor.fetchall()
    for s in sdata:
        print("{:<15} {:<15}".format(s[0], s[1]))
except:
    print("Error..")

#Distint function
#Use repeat once at a time
#for example we need all department names, rather than repeated all departments

print("{:<15}".format("Emp DName"))
try:
    sql="Select distinct(dname) from emp"
    mycursor.execute(sql)
    sdata=mycursor.fetchall()
    for s in sdata:
        print("{:<15}".format(s[0]))
except:
    print("Error..")

#MySQL SUM() Function

print("{:<15}".format("Order Amount SUM"))
try:
    sql="Select sum(order_amount) from orders"
    mycursor.execute(sql)
    sdata=mycursor.fetchall()
    for s in sdata:
        print("{:<15}".format(s[0])) # display one record
except:
    print("Error..")

#MySQL AVG() Function

print("{:<15}".format("Order Amount AVG"))
try:
    sql="Select avg(order_amount) from orders"
    mycursor.execute(sql)
    sdata=mycursor.fetchall()
    for s in sdata:
        print("{:<15}".format(s[0])) # display one record
except:
    print("Error..")

#MySQL COUNT() Function

print("{:<15}".format("Order Total Records"))
try:
    sql="Select count(*) from orders"
    mycursor.execute(sql)
    sdata=mycursor.fetchall()
    for s in sdata:
        print("{:<15}".format(s[0])) # display one record
except:
    print("Error..")

#MySQL IN(), NOT IN() Function
#In give passed data
#Not In  exclude passed data and show other data

print("{:<15} {:<15} {:<15}".format("Order Id","Order Date","Order Amount"))
try:
    sql="Select order_id,order_date,order_amount from orders where order_id in(1,6)"
    mycursor.execute(sql)
    sdata=mycursor.fetchall()
    for s in sdata:
        print("{:<15} {:<15} {:<15}".format(s[0],s[1],s[2])) # display one record
except:
    print("Error..")