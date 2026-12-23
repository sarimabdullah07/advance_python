from tkinter import *
from tkinter import messagebox
from db_Script import conn

def open_sales_entry():
    root = Tk()
    root.title("Sales Entry")
    root.geometry("890x700+230+18")
    root.overrideredirect(True)

    def sale():
        proid=pi.get().strip()
        custid=ci.get().strip()
        proqty=pq.get().strip()

        if len(proid)==0 or len(custid)==0 or len(proqty)==0:
            messagebox.showwarning("Warn!","All feilds must be filled")

        else:
            cursor5=conn.cursor()
            qs = '''
                INSERT INTO CP_Sales_data (p_id,c_id,sales_QTY)
                VALUES (%s, %s, %s)
            '''
            vs = (proid, custid, proqty)
            cursor5.execute(qs, vs)
            conn.commit()

            cursor5.execute("SELECT * FROM CP_Sales_data")
            for i in cursor5.fetchall():
                print(i)

            pi.set("")
            ci.set("")
            pq.set("")

    pi=StringVar()
    ci=StringVar()
    pq=StringVar()

    r=Frame(root)
    r.place(relx=0.5,rely=0.5,anchor=CENTER)
   
    Label(r, text="Sales Entry", font=("Times New Roman", 25, "bold"), fg="#0D3C46").grid(columnspan=2, padx=20, pady=5)
    
    Label(r, text="Enter Product ID (ex:10000): ", font=("Times New Roman", 15, "bold"), fg="#0D3C46").grid(row=1, column=0, padx=(0,20), pady=10, sticky=W)
    Entry(r, font=("Times New Roman", 15), textvariable=pi, fg="#0D3C46").grid(row=1, column=1, padx=(10,10), pady=10)

    Label(r, text="Enter Customer ID (ex: 20000): ", font=("Times New Roman", 15, "bold"), fg="#0D3C46").grid(row=2, column=0, padx=(0,20), pady=10, sticky=W)
    Entry(r, font=("Times New Roman", 15), textvariable=ci, fg="#0D3C46").grid(row=2, column=1, padx=(10,10), pady=10)

    Label(r, text="Enter Sales Quatity: ", font=("Times New Roman", 15, "bold"), fg="#0D3C46").grid(row=3, column=0, padx=(0,20), pady=10, sticky=W)
    Entry(r, font=("Times New Roman", 15), textvariable=pq, fg="#0D3C46").grid(row=3, column=1, padx=(10,10), pady=10)
    
    Button(r, text="Sale", command=sale, font=("Times New Roman", 15, "bold"), fg="#0D3C46", padx=50).grid(row=4, column=1, padx=20, pady=20)
    Button(r, text="Back", command=root.destroy, font=("Times New Roman", 15, "bold"), fg="#0D3C46", padx=50).grid(row=4, column=0, padx=20, pady=20)

    r.mainloop()
# open_sales_entry()