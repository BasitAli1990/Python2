#Join Introduction
#Inner join: Similar data of both tables
#Left join: Left table whole data and right data similar data
#Right join: Right table whole data and left table common data
#equal join: Similar to Inner join and use =
import pymysql as mq
mysql=mq.connect(
    host="localhost",
    user="root",
    password="",
    database="school"
)
mycursor=mysql.cursor()

print("\n Inner Join \n")
print("{:<15} {:<20} {:<20}".format("State Id", "State Name", "Country Id"))
try:
    sql="Select state.state_id,state.state_name,country.country_name from state inner join country on state.country_id=country.country_id"
    mycursor.execute(sql)
    sdata=mycursor.fetchall()
    for s in sdata:
        print("{:<15} {:<20} {:<20}".format(s[0],s[1],s[2]))
except:
    print("Error..")

#Left join
#Left Table whole data and right table common data
print("\n Left Join \n")
print("{:<15} {:<20} {:<20}".format("State Id", "State Name", "Country Id"))
try:
    sql="Select state.state_id,state.state_name,country.country_name from state left join country on state.country_id=country.country_id"
    mycursor.execute(sql)
    sdata=mycursor.fetchall()
    for s in sdata:
        print(s)
        print("{:<15} {:<20} {:<20}".format(s[0],s[1],s[2]))
except:
    print("Error..")

#Right Join
#Right Table whole data and left table common data
print("\n Right Join \n")
print("{:<15} {:<20} {:<20}".format("User Id", "User Name", "User Address"))
try:
    sql="Select user.user_id,user.user_name,user.user_address,orders.order_id,orders.order_amount from user right join orders on user.user_id=orders.user_id"
    mycursor.execute(sql)
    sdata=mycursor.fetchall()
    for s in sdata:
        print(s)
        print("{:<15} {:<20} {:<20}".format(s[0],s[1],s[2]))
except:
    print("Error..")

#Equal join
#No join keyword used
#like inner join,
print("\n Equi Join \n")
print("{:<15} {:<20} {:<20}".format("State Id", "State Name", "Country Id"))
try:
    sql="Select state.state_id,state.state_name,country.country_name from state,country where state.country_id=country.country_id"
    mycursor.execute(sql)
    sdata=mycursor.fetchall()
    for s in sdata:
        print("{:<15} {:<20} {:<20}".format(s[0],s[1],s[2]))
except:
    print("Error..")
#Self join
#Relation of a table to itself

try:
    sql="SELECT * from categories as c1, categories as c2 where c1.cat_id=c2.parent_id "
    mycursor.execute(sql)
    sdata=mycursor.fetchall()
    for a in sdatat:
        print(a)
except:
    pass

#mysql does not support full join
