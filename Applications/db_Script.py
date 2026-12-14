import mysql.connector

conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="bismillah",
    database="Celestial_Perfumes"
)
cursor = conn.cursor()

## Creating table
CP_Supplier_data = '''
    CREATE TABLE IF NOT EXISTS CP_Supplier_data
    (
        sup_id INT PRIMARY KEY AUTO_INCREMENT,
        sup_name VARCHAR(50) NOT NULL,
        sup_mobile VARCHAR(15) NOT NULL,
        sup_Email VARCHAR(50) NOT NULL,
        sup_transport_name VARCHAR(50) NOT NULL,
        sup_GSTIN VARCHAR(20) NOT NULL
    ) AUTO_INCREMENT=5000;
'''
cursor.execute(CP_Supplier_data)

## Inserting data
q = '''
INSERT INTO CP_Supplier_data (sup_name, sup_mobile, sup_Email, sup_transport_name, sup_GSTIN)
VALUES (%s, %s, %s, %s, %s)
'''
v = ("Charlie","7986640452","char4le@gmail.com","AjmalTF_transport","AJMLQK7518H2ZC")
cursor.execute(q, v)
conn.commit()

## Fetching data
sq = '''
SELECT * FROM CP_Supplier_data
'''
cursor.execute(sq)
for x in cursor.fetchall():
    print(x)

cursor.close()
conn.close()