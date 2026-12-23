from tkinter import *
from tkinter import messagebox
from db_Script import conn

def open_purchase_entry():
    root = Tk()
    root.title("Purchase Entry")
    root.geometry("890x700+230+18")
    root.overrideredirect(True)

    def purchase():
        supid=sid.get().strip()
        proid=pid.get().strip()
        proqty=pqty.get().strip()

        if len(supid)==0 or len(proid)==0 or len(proqty)==0:
            messagebox.showwarning("Warn!","All feilds must be filled")

        else:
            cursor4=conn.cursor()
            qpur = '''
                INSERT INTO CP_Purchase_data (sup_id,p_id,pur_QTY)
                VALUES (%s, %s, %s)
            '''
            vpur = (supid,proid,proqty)
            cursor4.execute(qpur, vpur)
            conn.commit()

            cursor4.execute("SELECT * FROM CP_Purchase_data")
            for i in cursor4.fetchall():
                print(i)

            sid.set("")
            pid.set("")
            pqty.set("")

    sid=StringVar()
    pid=StringVar()
    pqty=StringVar()

    r=Frame(root)
    r.place(relx=0.5,rely=0.5,anchor=CENTER)
   
    Label(r, text="Purchase Entry", font=("Times New Roman", 25, "bold"), fg="#0D3C46").grid(columnspan=2, padx=20, pady=5)
    
    Label(r, text="Enter Supplier ID (ex: 5000): ", font=("Times New Roman", 15, "bold"), fg="#0D3C46").grid(row=1, column=0, padx=(0,20), pady=10, sticky=W)
    Entry(r, font=("Times New Roman", 15),textvariable=sid, fg="#0D3C46").grid(row=1, column=1, padx=(10,10), pady=10)

    Label(r, text="Enter Product ID (ex: 10000): ", font=("Times New Roman", 15, "bold"), fg="#0D3C46").grid(row=2, column=0, padx=(0,20), pady=10, sticky=W)
    Entry(r, font=("Times New Roman", 15),textvariable=pid, fg="#0D3C46").grid(row=2, column=1, padx=(10,10), pady=10)

    Label(r, text="Enter Product Quantity: ", font=("Times New Roman", 15, "bold"), fg="#0D3C46").grid(row=3, column=0, padx=(0,20), pady=10, sticky=W)
    Entry(r, font=("Times New Roman", 15),textvariable=pqty, fg="#0D3C46").grid(row=3, column=1, padx=(10,10), pady=10)
    
    Button(r, text="purchase", command=purchase, font=("Times New Roman", 15, "bold"), fg="#0D3C46",padx=50).grid(row=4, column=1, padx=20, pady=20)
    Button(r, text="Back", command=root.destroy, font=("Times New Roman", 15, "bold"), fg="#0D3C46",padx=50).grid(row=4, column=0, padx=20, pady=20)

    r.mainloop()