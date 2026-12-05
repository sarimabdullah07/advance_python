import mysql.connector
try:
    conn=mysql.connector.connect(
        host="localhost",
        user="root",
        password="bismillah",
        database="new_db_py"
    )
    mycursor=conn.cursor()
    '''
    mycursor.execute("CREATE DATABASE IF NOT EXISTS new_db_py")
    mycursor.execute("SHOW DATABASES")
    for i in mycursor:
        print(i)
    '''
   
    # q='''
    #     CREATE TABLE IF NOT EXISTS new_tables_prod(
    #     pid INT PRIMARY KEY AUTO_INCREMENT,
    #     pname VARCHAR(50) NOT NULL,
    #     price DECIMAL(10,2) NOT NULL,
    #     stock_qty INT NOT NULL,
    #     supplier_name VARCHAR(50) NOT NULL)
    # '''
    
    # mycursor.execute(q)
    
    # mycursor.execute("SHOW TABLES")
    # for j in mycursor:
    #     print(j)
    
    # iq='''
    #     INSERT INTO new_tables_prod(pname,price,stock_qty,supplier_name)
    #     VALUES("Mobile",17889,2,"Realmi")
    # '''
    # mycursor.execute(iq)
    # conn.commit()

    dq = "DELETE FROM new_tables_prod WHERE pid = 12"
    mycursor.execute(dq)
    conn.commit()

    c=float(input("Enter your lowest Bugdet: "))
    sn=input("Enter Supplier Name: ")
    q1='''
    SELECT * FROM new_tables_prod
    WHERE supplier_name=%s AND price>%s
    Order by pid
    LIMIT 5
    '''

    # sq='''
    #      SELECT * FROM new_tables_prod
    # '''

    mycursor.execute(q1,(sn, c))
    # mycursor.execute(sq)
    for k in mycursor.fetchall():
        print(k[0],": ", k[1],"\t", float(k[2]),"\t", k[3],"\t", k[4])

    conn.close()
except:
    print("Unable to connect!")

