# import mysql.connector
# mydb=mysql.connector.connect(
#     host="localhost",
#     user="root",
#     password="root",
#     db="mydatabase"
# )
# print("leo")
# mycursor = mydb.cursor()
# mycursor.execute("CREATE DATABASE mydatabase")
# print("Databse 'mydatabase' created successfully")
# mycursor.execute("SHOW DATABASES")
# print("Available Databases:")
# for db in mycursor:
#     print(db)
# mycursor.execute("CREATE TABLE customers(name VARCHAR(30),address VARCHAR(50))")
# print("done")
# mycursor.execute("SHOW TABLES")
# print("Tables in 'mydatabase':")
# for table in mycursor:
#     print(table)
# insert_query="INSERT INTO customers (name,address) VALUES(%s,%s)" 
# # data =("john","Highway 21")
# mycursor.execute(insert_query,data)
# mydb.commit()
# print(mycursor.rowcount,"record inserted.")
# record=[
#     ('peter','Lowstreet 4'),
#     ('Amy','Apple st 652'),
#     ('Hannah','Mountain 21'),
#     ('Michael','valley 345'),
#     ('devika','yellow garden 2'),
#     ('Richard','Green Grass 1'),
#     ('Ben','park lane 38'),
#     ('viola','sideway 1633')
# ]
# mycursor.executemany(insert_query,record)
# mydb.commit()
# print(mycursor.rowcount,"record inserted.")
# query="SELECT * FROM customers WHERE address=%s "
# address=("yellow garden 2",)
# mycursor.execute(query,address)
# results=mycursor.fetchall()
# print("customers with address'yellow garden 2':")
# for row in results:
#     print(row)
# query="SELECT * FROM customers ORDER BY name "
# mycursor.execute(query)
# results=mycursor.fetchall()
# print("customers sorted by name (A-Z):")
# for row in results:
#     print(row)
# query="SELECT * FROM customers ORDER BY name DESC"
# mycursor.execute(query)
# results=mycursor.fetchall()
# print("customers sorted by name(Z-A):")
# for row in results:
#     print(row)
# query="DELETE  FROM customers WHERE address=%s "
# address=("Mountain 21",)
# mycursor.execute(query,address)
# mydb.commit()
# print(mycursor.rowcount
# for row in results:
#     print(row)
import pymongo
print("pyMongo Here..")