from tkinter import *
from db_Script import conn
from tkinter import messagebox

def open_product_entry():
    root = Tk()
    root.title("Product Entry")
    root.geometry("890x700+230+18")
    root.overrideredirect(True)

    def submit():
        pname=pn.get().strip()
        pcat=pc.get().strip()
        pprice=pp.get().strip()
        pdesc=pd.get().strip()

        if len(pname)==0 or len(pcat)==0 or len(pprice)==0:
            messagebox.showwarning("Warning!","All feilds should be filled...")
        else:
            cursor1=conn.cursor()
            insert_product = '''
                INSERT INTO CP_Products_data (p_name, p_category, p_price, p_description)
                VALUES (%s, %s, %s, %s)
            '''
            ins_pro=(pname,pcat,pprice,pdesc)
            cursor1.execute(insert_product,ins_pro)
            conn.commit()

            cursor1.execute("SELECT * FROM CP_Products_data")
            for i in cursor1.fetchall():
                print(i)

            pn.set("")
            pc.set("")
            pp.set("")
            pd.set("")

    pn=StringVar()
    pc=StringVar()
    pp=StringVar()
    pd=StringVar()

    r = Frame(root)
    r.place(relx=0.5, rely=0.5, anchor=CENTER)

    Label(r, text="Product(Perfumes) Entry", font=("Times New Roman", 25, "bold"), fg="#0D3C46").grid(columnspan=2, padx=20, pady=5)
    
    Label(r, text="Enter Product Name: ", font=("Times New Roman", 15, "bold"), fg="#0D3C46").grid(row=1, column=0, padx=(0,20), pady=10, sticky=W)
    Entry(r, font=("Times New Roman", 15),textvariable=pn, fg="#0D3C46").grid(row=1, column=1, padx=(10,10), pady=10)

    Label(r, text="Enter Product Category: ", font=("Times New Roman", 15, "bold"), fg="#0D3C46").grid(row=2, column=0, padx=(0,20), pady=10, sticky=W)
    Entry(r, font=("Times New Roman", 15),textvariable=pc, fg="#0D3C46").grid(row=2, column=1, padx=(10,10), pady=10)

    Label(r, text="Enter Product Price: ", font=("Times New Roman", 15, "bold"), fg="#0D3C46").grid(row=3, column=0, padx=(0,20), pady=10, sticky=W)
    Entry(r, font=("Times New Roman", 15),textvariable=pp, fg="#0D3C46").grid(row=3, column=1, padx=(10,10), pady=10)

    Label(r, text="Description (Optional): ", font=("Times New Roman", 15, "bold"), fg="#0D3C46").grid(row=4, column=0, padx=(0,20), pady=10, sticky=W)
    Entry(r, font=("Times New Roman", 15),textvariable=pd, fg="#0D3C46").grid(row=4, column=1, padx=(10,10), pady=10)

    Button(r, text="Submit", command=submit, font=("Times New Roman", 15, "bold"), fg="#0D3C46",padx=50).grid(row=5, column=1, padx=20, pady=20)
    Button(r, text="Back", command=root.destroy, font=("Times New Roman", 15, "bold"), fg="#0D3C46",padx=50).grid(row=5, column=0, padx=20, pady=20)

    r.mainloop()
