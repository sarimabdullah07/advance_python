import mysql.connector
try:
## Connecting SQL ##
    conn=mysql.connector.connect(
        host="localhost",
        user="root",
        password="bismillah"
    )
    mycursor=conn.cursor()

## Creating Database ##
    '''
    mycursor.execute("CREATE DATABASE IF NOT EXISTS scent_inventory_db")
    mycursor.execute("SHOW DATABASES")
    for i in mycursor:
        print(i)
    '''

## Creating table ##
    supplier_table='''
        CREATE TABLE IF NOT EXISTS SI_Supplier_data
        (
            sup_id INT PRIMARY KEY AUTO_INCREMENT,
            sup_name VARCHAR(50) NOT NULL,
            sup_gst VARCHAR(20) NOT NULL,
            sup_mob VARCHAR(12) NOT NULL 
        ) AUTO_INCREMENT=5000;
    '''

    product_table='''
        CREATE TABLE IF NOT EXISTS SI_product_data
        (
            p_id INT PRIMARY KEY AUTO_INCREMENT,
            p_name VARCHAR(40) NOT NULL,
            p_price DECIMAL(15,2) NOT NULL
        ) AUTO_INCREMENT=10000;
    '''

    purchase_table='''
        CREATE TABLE IF NOT EXISTS SI_purchase_data
        (
            pur_id INT PRIMARY KEY AUTO_INCREMENT,
            sup_id INT,
            p_id INT,
            pur_QTY DECIMAL(20,1) NOT NULL,
            pur_time timestamp default current_timestamp,
            FOREIGN KEY (sup_id) REFERENCES SI_Supplier_data(sup_id),
            FOREIGN KEY (p_id) REFERENCES SI_product_data(p_id)
        );
    '''

    

except:
    print("There are some mistakes occured")