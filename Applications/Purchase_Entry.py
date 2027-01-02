from tkinter import *
from tkinter import messagebox
from db_Script import conn
from tkinter import ttk


def open_purchase_entry():
    root = Tk()
    root.title("Purchase Entry")
    root.geometry("890x700+230+18")
    root.overrideredirect(True)
    prod_id=StringVar()

    def show_supplier(event):
        print("hi")
        cursor=conn.cursor()
        sup_id=sid.get()
        query='''SELECT * FROM CP_Supplier_data WHERE sup_id=%s'''
        cursor.execute(query,(sup_id,1))
        selected_supplier = cursor.fetchone()[1]
        supp_name.delete(0,END)
        supp_name.insert(query, (sup_id,))

    def show_products(event):
        print("bye")
        print(prod_id.get())
        # cursor=conn.cursor()
        # selected_id=pid.get()
        # print(selected_id)
        # query='''SELECT * FROM CP_Products_data WHERE p_id=%s'''
        # cursor.execute(query,(selected_id,))
        # selected_product = cursor.fetchone()
        # print(selected_product)
        # supp_name.delete(0,END)
        # supp_name.insert(0,selected_product)

    def purchase():
        supid=sid.get().strip()
        # proid=prod_id.get().strip()
        proqty=pqty.get().strip()

        if len(supid)==0 or len(proid)==0 or len(proqty)==0:
            messagebox.showwarning("Warn!","All feilds must be filled")

        else:
            cursor4=conn.cursor()
            qpur = '''
                INSERT INTO CP_Purchase_data (sup_name, p_name, p_price, pur_qty)
                VALUES (%s, %s, %s, %s)
                '''
            vpur = (supid,proid,proqty)
            cursor4.execute(qpur, vpur)
            conn.commit()

            cursor4.execute("SELECT * FROM CP_Purchase_data")
            for i in cursor4.fetchall():
                print(i)

            # sid.set("")
            # pid.set("")
            # pqty.set("")

    r=Frame(root)
    r.place(relx=0.5,rely=0.5,anchor=CENTER)
    
    pqty=StringVar()

    all_sup_IDs=[]
    sid=StringVar()
    cursor=conn.cursor()
    cursor.execute("SELECT * FROM CP_Supplier_data")
    for x in cursor.fetchall():
        all_sup_IDs.append(x[0])

    all_prod_IDs=[]
    
    cursor=conn.cursor()
    cursor.execute("SELECT * FROM CP_Products_data")
    for x in cursor.fetchall():
        all_prod_IDs.append(x[0])

    Label(r, text="Purchase Entry", font=("Times New Roman", 25, "bold"), fg="#0D3C46").grid(columnspan=3, padx=20, pady=5)
    
    Label(r, text="Enter Supplier ID : ", font=("Times New Roman", 15, "bold"), fg="#0D3C46").grid(row=1, column=0, padx=(0,20), pady=10, sticky=W)
    supp_name=Entry(r, font=("Times New Roman", 15),textvariable=sid, fg="#0D3C46")
    supp_name.grid(row=1, column=2, padx=(10,10), pady=10)
    
    # -----Combobox Suppliers------ #
    sup_cb = ttk.Combobox(r, values=all_sup_IDs, font=("Times New Roman", 15), textvariable=sid, foreground="#0D3C46")
    sup_cb.grid(row=1, column=1, padx=(10, 10), pady=10)
    # sup_cb.bind("<<ComboboxSelected>>", show_supplier)

    Label(r, text="Enter Product ID : ", font=("Times New Roman", 15, "bold"), fg="#0D3C46").grid(row=2, column=0, padx=(0,20), pady=10, sticky=W)
    prodd_name=Entry(r, font=("Times New Roman", 15),textvariable="", fg="#0D3C46")
    prodd_name.grid(row=2, column=2, padx=(10,10), pady=10)
    
    # -----Combobox Products------ #
    p_cb = ttk.Combobox(r, values=all_prod_IDs, font=("Times New Roman", 15), textvariable=prod_id, foreground="#0D3C46")
    p_cb.grid(row=2, column=1, padx=(10, 10), pady=10)
    p_cb.bind("<<ComboboxSelected>>", show_products)

    Label(r, text="Enter Product Quantity: ", font=("Times New Roman", 15, "bold"), fg="#0D3C46").grid(row=3, column=0, padx=(0,20), pady=10, sticky=W)
    Entry(r, font=("Times New Roman", 15),textvariable=pqty, fg="#0D3C46").grid(row=3, column=1, padx=(10,10), pady=10)

    Label(r, text="Purchase Amount: ", font=("Times New Roman", 15, "bold"), fg="#0D3C46").grid(row=4, column=0, padx=(0,20), pady=10, sticky=W)
    Entry(r, font=("Times New Roman", 15),textvariable=pqty, fg="#0D3C46").grid(row=4, column=1, padx=(10,10), pady=10)

    Button(r, text="purchase", command=purchase, font=("Times New Roman", 15, "bold"), fg="#0D3C46",padx=50).grid(row=5, column=1, padx=20, pady=20)
    Button(r, text="Back", command=root.destroy, font=("Times New Roman", 15, "bold"), fg="#0D3C46",padx=50).grid(row=5, column=0, padx=20, pady=20)

    r.mainloop()