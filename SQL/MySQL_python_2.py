import mysql.connector
try:
    conn=mysql.connector.connect(
        host="localhost",
        user="root",
        password="bismillah",
        database="new_db1_py"
    )
    mycursor=conn.cursor()
    
    # mycursor.execute("CREATE DATABASE IF NOT EXISTS new_db1_py")
    # mycursor.execute("SHOW DATABASES")
    # for i in mycursor:
    #     print(i)

    # q='''
    #     CREATE TABLE IF NOT EXISTS new_tables1_prod(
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
    
    prod=[("Mobile",57500,6,"Apple"),
          ("Laptop",67000,4,"HP"),
          ("Laptop",37889,3,"Lenvo"),
          ("Mobile",17449,5,"Realmi"),
          ("P_Com",97500,2,"Apple"),
          ("P_Com",87920,7,"Zebronics"),
          ("Mobile",25000,8,"Xiaomi"),
          ("Laptop",31600,1,"Xiaomi")]


    # iq='''
    #     INSERT INTO new_tables1_prod(pname,price,stock_qty,supplier_name)
    #     VALUES(%s,%s,%s,%s)
    # '''
    # mycursor.executemany(iq,prod)
    # conn.commit()
    
    # a=[45,46,47,48]
    # for i in a:
    #     dq = '''DELETE FROM new_tables1_prod WHERE pid = %s'''
    #     mycursor.execute(dq,(i,))
    # conn.commit()

    sq='''
         SELECT * FROM new_tables1_prod
    '''

#     mycursor.execute(q1,(sn, c))
    
    mycursor.execute(sq)
    for k in mycursor.fetchall():
        print(k[0],": ", k[1],"\t", float(k[2]),"\t", k[3],"\t", k[4])

    conn.close()
except:
    print("Unable to connect!")

