import mysql.connector

conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="Sarim@7002",
    database="Celestial_Perfumes"
)
cursor = conn.cursor()

## Creating table
CP_Products_data = '''
    CREATE TABLE IF NOT EXISTS CP_Products_data
    (
        p_id INT PRIMARY KEY AUTO_INCREMENT,
        p_name VARCHAR(50) NOT NULL,
        p_category VARCHAR(50) NOT NULL,
        p_price DECIMAL(15,2) NOT NULL,
        p_description VARCHAR(50)
    ) AUTO_INCREMENT=10000;
'''
cursor.execute(CP_Products_data)

## Inserting data
q = '''
INSERT INTO CP_Products_data (p_name, p_category, p_price, p_description)
VALUES (%s, %s, %s, %s)
'''
v = ("Musk & Rose","Light",759.34,"pale_colour & Arabian scent")
cursor.execute(q, v)
conn.commit()

## Fetching data
sq = '''
SELECT * FROM CP_Products_data
'''
cursor.execute(sq)
for x in cursor.fetchall():
    print(x)

cursor.close()
conn.close()