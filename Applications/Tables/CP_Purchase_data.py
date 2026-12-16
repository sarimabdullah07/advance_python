import mysql.connector

conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="Sarim@7002",
    database="Celestial_Perfumes"
)
cursor = conn.cursor()

## Creating table
CP_Purchase_data = '''
    CREATE TABLE IF NOT EXISTS CP_Purchase_data
    (
        pur_id INT PRIMARY KEY AUTO_INCREMENT,
        sup_id INT,
        p_id INT,
        pur_QTY DECIMAL(15,2) NOT NULL,
        pur_date timestamp default current_timestamp,
        FOREIGN KEY (sup_id) REFERENCES CP_Supplier_data(sup_id),
        FOREIGN KEY (p_id) REFERENCES CP_Products_data(p_id)
    ) AUTO_INCREMENT=30000;
'''
cursor.execute(CP_Purchase_data)

## Inserting data
q = '''
INSERT INTO CP_Purchase_data (sup_id,p_id,pur_QTY)
VALUES (%s, %s, %s)
'''
v = (5000,10000,2.00)
cursor.execute(q, v)
conn.commit()

## Fetching data
sq = '''
SELECT * FROM CP_Purchase_data
'''
cursor.execute(sq)
for x in cursor.fetchall():
    print(x[0], x[1], x[2], x[3], x[4].strftime("%Y-%m-%d %H:%M:%S"))

cursor.close()
conn.close()