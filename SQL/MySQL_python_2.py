import mysql.connector
## connecting sql ##
try:
    conn=mysql.connector.connect(
        host="localhost",
        user="root",
        password="bismillah",
        database="new_db1_py"
    )
    mycursor=conn.cursor()
## Creating Database  ## 
    # mycursor.execute("CREATE DATABASE IF NOT EXISTS new_db1_py")
    # mycursor.execute("SHOW DATABASES")
    # for i in mycursor:
    #     print(i)

## Creating table ##
    # q='''
    #     CREATE TABLE IF NOT EXISTS new_tables1_prod(
    #     pid INT PRIMARY KEY AUTO_INCREMENT,
    #     pname VARCHAR(50) NOT NULL,
    #     price DECIMAL(10,2) NOT NULL,
    #     stock_qty INT NOT NULL,
    #     supplier_name VARCHAR(50) NOT NULL)
    # '''
    # mycursor.execute(q)
    
## Display tables ##
    # mycursor.execute("SHOW TABLES")
    # for j in mycursor:
    #     print(j)
    
## Multiple Entries ##
    # prod=[("Mobile",57500,6,"Apple"),
    #       ("Laptop",67000,4,"HP"),
    #       ("Laptop",37889,3,"Lenvo"),
    #       ("Mobile",17449,5,"Realmi"),
    #       ("P_Com",97500,2,"Apple"),
    #       ("P_Com",87920,7,"Zebronics"),
    #       ("Mobile",25000,8,"Xiaomi"),
    #       ("Laptop",31600,1,"Xiaomi")]

## Inserting Multiple Entries ##
    # iq='''
    #     INSERT INTO new_tables1_prod(pname,price,stock_qty,supplier_name)
    #     VALUES(%s,%s,%s,%s)
    # '''
    # mycursor.executemany(iq,prod)
    # conn.commit()
    
## Delecting Multiple rows ##
    # a=[11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,41,42,43,44]
    # for i in a:
    #     dq = '''DELETE FROM new_tables1_prod WHERE pid = %s'''
    #     mycursor.execute(dq,(i,))
    # conn.commit()
    
## Updating ##
    sup=input("Enter Supplier name to Update: ")
    mycursor.execute("Update products SET p")

## Select all rows ##
    sq='''
         SELECT * FROM new_tables1_prod
    '''

## Display whole table ##
    mycursor.execute(sq)
    for k in mycursor.fetchall():
        print(k[0],": ", k[1],"\t", float(k[2]),"\t", k[3],"\t", k[4])

    conn.close()
except:
    print("Unable to connect!")

