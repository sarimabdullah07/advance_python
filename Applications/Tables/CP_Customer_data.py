import mysql.connector

conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="Sarim@7002",
    database="Celestial_Perfumes"
)
cursor = conn.cursor()

# cd='''
#     CREATE DATABASE IF NOT EXISTS Celestial_Perfumes
# '''
# cursor.execute(cd)

## Creating table
CP_Customer_data = '''
    CREATE TABLE IF NOT EXISTS CP_Customer_data
    (
        c_id INT PRIMARY KEY AUTO_INCREMENT,
        c_name VARCHAR(50) NOT NULL,
        c_gender VARCHAR(20) NOT NULL CHECK (c_gender IN ('Male', 'Female', 'Prefer not to say')),
        c_city VARCHAR(50) NOT NULL,
        c_contact_num VARCHAR(20) NOT NULL
    ) AUTO_INCREMENT=20000;
'''
cursor.execute(CP_Customer_data)

## Inserting data
q = '''
INSERT INTO CP_Customer_data (c_name, c_gender, c_city, c_contact_num)
VALUES (%s, %s, %s, %s)
'''
v = ("Abdurrahman","Male","Mumbra","9022875500")
cursor.execute(q, v)
conn.commit()

## Fetching data
sq = '''
SELECT * FROM CP_Customer_data
'''
cursor.execute(sq)
for x in cursor.fetchall():
    print(x)

cursor.close()
conn.close()