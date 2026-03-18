import mysql.connector


try:
    con = mysql.connector.connect(host="localhost",port=3306,user="root",passwd="root",database="mydb")
    # con = mysql.connector.connect(host="localhost",port=3307,user="root",passwd="root",database="mydb")
    curs = con.cursor() #create cursor
    curs.execute("select * from caldata")

    for row in curs:
        print(row[0],row[1],row[2],row[3])

    con.close()

except:
    print("Connection is fail or unsuccessful...")

print("Finished...")