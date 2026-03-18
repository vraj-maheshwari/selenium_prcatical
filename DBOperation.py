# insert, update, delete

insert_query = "insert into student values(104,'jay')"
update_query = "update student set sname = 'Mary' where sid=104;"
delete_query = "delete from student where sid=104;"

import mysql.connector


try:
    # con = mysql.connector.connect(host="localhost",port=3306,user="root",passwd="root",database="mydb")
    con = mysql.connector.connect(host="localhost",port=3306,user="root",passwd="root",database="mydb")
    curs = con.cursor() #create cursor
    # curs.execute("insert into student values(104,'jay')") # execute query through cursor

    # curs.execute(insert_query)
    curs.execute(update_query) # execute query through cursor
    # curs.execute(delete_query)

    con.commit() # commit transaction
    con.close()

except:
    print("Connection is fail or unsuccessful...")

print("Finished...")