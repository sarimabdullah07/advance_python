import mysql.connector

conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="Sarim@7002",
    database="Celestial_Perfumes"
)
cursor = conn.cursor()

## Creating table
CP_Sales_data = '''
    CREATE TABLE IF NOT EXISTS CP_Sales_data
    (
        sales_id INT PRIMARY KEY AUTO_INCREMENT,
        p_id INT,
        c_id INT,
        sales_QTY DECIMAL(15,2) NOT NULL,
        sales_date timestamp default current_timestamp,
        FOREIGN KEY (p_id) REFERENCES CP_Products_data(p_id),
        FOREIGN KEY (c_id) REFERENCES CP_Customer_data(c_id)
    ) AUTO_INCREMENT=40000;
'''
cursor.execute(CP_Sales_data )

## Inserting data
q = '''
INSERT INTO CP_Sales_data (p_id,c_id,sales_QTY)
VALUES (%s, %s, %s)
'''
v = (10000,20000,470)
cursor.execute(q, v)
conn.commit()

## Fetching data
sq = '''
SELECT * FROM CP_Sales_data
'''
cursor.execute(sq)
for x in cursor.fetchall():
    print(x[0], x[1], x[2], x[3], x[4].strftime("%Y-%m-%d %H:%M:%S"))

cursor.close()
conn.close()