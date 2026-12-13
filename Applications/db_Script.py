import mysql.connector

conn=mysql.connector.connect(
    host="localhost",
    user="root",
    password="bismillah",
    database="Celestial_Perfumes"
)
cursor=conn.cursor()


## Create database
'''
cursor.execute("CREATE DATABASE IF NOT EXISTS Celestial_Perfumes")
cursor.execute("SHOW DATABASES")
for i in cursor:
    print(i)
'''

## Creating table ##
supplier_table='''
    CREATE TABLE IF NOT EXISTS CP_Supplier_data
    (
        sup_id INT PRIMARY KEY AUTO_INCREMENT,
        sup_name VARCHAR(50) NOT NULL,
        sup_mobile VARCHAR(10) NOT NULL,
        sup_Email VARCHAR(25) NOT NULL,
        sup_transport_name VARCHAR(50) NOT NULL, 
        sup_GSTIN VARCHAR(20) NOT NULL
    ) AUTO_INCREMENT=5000;
'''
cursor.execute(supplier_table)

# product_table='''
#     CREATE TABLE IF NOT EXISTS SI_product_data
#     (
#         p_id INT PRIMARY KEY AUTO_INCREMENT,
#         p_name VARCHAR(40) NOT NULL,
#         p_price DECIMAL(15,2) NOT NULL
#     ) AUTO_INCREMENT=10000;
# '''

#     purchase_table='''
#         CREATE TABLE IF NOT EXISTS SI_purchase_data
#         (
#             pur_id INT PRIMARY KEY AUTO_INCREMENT,
#             sup_id INT,
#             p_id INT,
#             pur_QTY DECIMAL(20,1) NOT NULL,
#             pur_time timestamp default current_timestamp,
#             FOREIGN KEY (sup_id) REFERENCES SI_Supplier_data(sup_id),
#             FOREIGN KEY (p_id) REFERENCES SI_product_data(p_id)
#         );
#     '''

iq='''
INSERT INTO CP_Supplier_data(sup_name,sup_mobile,sup_Email,sup_transport_name,sup_GSTIN)
VALUES("Alice","9876543210","Alice123@gmail.com","UnionXR_transport","QKJPIK5519H2ZC")
'''
cursor.execute(iq)
conn.commit
sq='''
SELECT * FROM CP_Supplier_data
'''

cursor.execute(sq)
conn.close()