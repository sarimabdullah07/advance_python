import mysql.connector
try:
    conn=mysql.connector.connect(
        host="localhost",
        user="root",
        password="bismillah"
        database="new_db_py"
    )
    mycursor=conn.cursor()
    '''
    mycursor.execute("CREATE DATABASE IF NOT EXISTS new_db_py")
    mycursor.execute("SHOW DATABASES")
    for i in mycursor:
        print(i)
    '''
    q='''
        CREATE TABLE new_tables_prod(
        pid INT PRIMARY KEY AUTO_INCREMENT,
        pname VARCHAR(50) NOT NULL,
        price DECIMAL(10,2) NOT NULL,
        stock_qty INT NOT NULL,
        supplier_name VARCHAR(50) NOT NULL)
    '''
    mycursor.execute(q)
    # '''
    # mycursor.execute("SHOW TABLES")
    # for j in mycursor:
    #     print(j)
    # '''
except:
    print("Unable to connect!")
