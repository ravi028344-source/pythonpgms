import mysql.connector

print("Trying to connect")
connectdb=mysql.connector.connect(
    host='localhost',
    user='root',
    password='database',
    database='wepp'
    )
print("Connected successfully")
cursor1=connectdb.cusor()
#cursor1.execute("Select * from ")
connectdb.close()
