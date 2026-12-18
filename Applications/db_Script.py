import mysql.connector

conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="Sarim@7002",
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





# ## Inserting data into CP_Supplier_data 
# qsup = '''
# INSERT INTO CP_Supplier_data (sup_name, sup_mobile, sup_Email, sup_transport_name, sup_GSTIN)
# VALUES (%s, %s, %s, %s, %s)
# '''
# vsup = ("Goerge","9028254518","xyzgeorge@gmail.com","OudTC_transport","GRGEY7518H2ZC")
# cursor.execute(qsup, vsup)
# conn.commit()

# ## Inserting data into CP_Products_data
# qp = '''
# INSERT INTO CP_Products_data (p_name, p_category, p_price, p_description)
# VALUES (%s, %s, %s, %s)
# '''
# vp = ("Jannatul_Firdaus","Dark",1249.7,"Green_colour & Arabian scent")
# cursor.execute(qp, vp)
# conn.commit()

# ## Inserting data into CP_Customer_data
# qc = '''
# INSERT INTO CP_Customer_data (c_name, c_gender, c_city, c_contact_num)
# VALUES (%s, %s, %s, %s)
# '''
# vc = ("Majid","Male","Delhi","8874875500")
# cursor.execute(qc, vc)
# conn.commit()

# ## Inserting data into CP_Purchase_data
# qpur = '''
# INSERT INTO CP_Purchase_data (sup_id,p_id,pur_QTY)
# VALUES (%s, %s, %s)
# '''
# vpur = (5000,10000,2.00)
# cursor.execute(qpur, vpur)
# conn.commit()

# ## Inserting data into CP_Sales_data
# qs = '''
# INSERT INTO CP_Sales_data (p_id,c_id,sales_QTY)
# VALUES (%s, %s, %s)
# '''
# vs = (10010,20003,1800.7)
# cursor.execute(qs, vs)
# conn.commit()



## DELETION
# l=[30005,30006,30003,30002]
# for i in l:
#     a='''DELETE FROM CP_Purchase_data
#         WHERE pur_id= %s'''
#     cursor.execute(a,(i,))
# conn.commit()



##--- SHOWING TABLE ---##
table_list=["CP_Products_data","CP_Supplier_data","CP_Customer_data"]
for i in table_list:
    print("\n\n")
    sq =f'''SELECT * FROM {i}'''
    cursor.execute(sq)
    for x in cursor.fetchall():
        print(x)

##--- SHOWING TABLE with TIME ---##
table_list1=["CP_Purchase_data","CP_Sales_data"]
for i in table_list1:
    print("\n\n")
    sq1 = f'''
    SELECT * FROM {i}
    '''
    cursor.execute(sq1)
    for x in cursor.fetchall():
        print(x[0], x[1], x[2], x[3], x[4].strftime("%Y-%m-%d %H:%M:%S"))


cursor.close()
conn.close()