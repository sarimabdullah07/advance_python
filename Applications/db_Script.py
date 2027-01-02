import mysql.connector

conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="bismillah",
    database="Celestial_Perfumes"
)
# print(conn)
# '''
cursor = conn.cursor()
#_________________________________________________________________________________________________________#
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
        sup_name VARCHAR(50),
        p_name VARCHAR(50),
        p_price DECIMAL(15,2),
        pur_qty DECIMAL(15,2) NOT NULL,
        pur_amount DECIMAL(15,2) GENERATED ALWAYS AS (p_price * pur_qty) STORED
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

CP_Stock_List = '''
CREATE TABLE IF NOT EXISTS CP_Stock_List (
    stk_id INT PRIMARY KEY AUTO_INCREMENT,
    sup_id INT,
    p_id INT,
    Available_stock DECIMAL(15,2) DEFAULT 0,
    FOREIGN KEY (sup_id) REFERENCES CP_Supplier_data(sup_id),
    FOREIGN KEY (p_id) REFERENCES CP_Products_data(p_id)
) AUTO_INCREMENT=100;
'''
cursor.execute(CP_Stock_List)

# #_________________________________________________________________________________________________________#


# #___________CP_Supplier_data___________#
# qsup = '''
# INSERT INTO CP_Supplier_data (sup_name, sup_mobile, sup_Email, sup_transport_name, sup_GSTIN)
# VALUES (%s, %s, %s, %s, %s)
# '''
# vsup = ("Mary","9988721140","mary712@gmail.com","Latafa_transport","JHFSA5845H2ZC")
# cursor.execute(qsup, vsup)
# conn.commit()

#___________CP_Products_data___________#
# qp = '''
# INSERT INTO CP_Products_data (p_name, p_category, p_price, p_description)
# VALUES (%s, %s, %s, %s)
# '''
# vp = ("Hajr-e-Aswad","Dark",874.45,"Black_colour & Arabian scent")
# cursor.execute(qp, vp)
# conn.commit()

#___________CP_Customer_data___________#
# qc = '''
# INSERT INTO CP_Customer_data (c_name, c_gender, c_city, c_contact_num)
# VALUES (%s, %s, %s, %s)
# '''
# vc = ("Abdurraheem","Male","Malegaon","8754721634")
# cursor.execute(qc, vc)
# conn.commit()

#___________SELECT CP_Purchase_data___________#
# qpur = '''
# INSERT INTO CP_Purchase_data (sup_name, p_name, p_price, pur_qty)
# VALUES (%s, %s, %s, %s)
# '''
# vpur = ("Al-Haramain", "Rose Perfume", 879, 78.409)
# cursor.execute(qpur, vpur)
# conn.commit()


#___________CP_Sales_data___________#
# qs = '''
# INSERT INTO CP_Sales_data (p_id,c_id,sales_QTY)
# VALUES (%s, %s, %s)
# '''
# vs = (10002,20002,4.00)
# cursor.execute(qs, vs)
# conn.commit()

#_________________________________________________________________________________________________________#
# List=["CP_Customer_data","CP_Supplier_data","CP_Products_data","CP_Purchase_data","CP_Sales_data"]
# List=["CP_Purchase_data"]
# sup_ids=[]
# for i in CP_Purchase_data:
#     print("\n")
#     sq = f'''
#     SELECT * FROM {i}
#     '''
#     cursor.execute(sq)
#     for x in cursor.fetchall():
#         sup_ids.append(x[0])
#         print(x)
#         print(sup_ids)

# conn.close()