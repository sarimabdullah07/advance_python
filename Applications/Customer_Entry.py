from tkinter import *
from tkinter import messagebox
from db_Script import conn

def open_customer_entry():
    root = Tk()
    root.title("Customer Entry")
    root.geometry("890x700+230+18")
    root.overrideredirect(True)

    def submit():
        cname=cn.get().strip()
        cgen=cg.get().strip()
        ccity=cc.get().strip()
        cmob=cm.get().strip()

        if len(cname)==0 or len(cgen)==0 or len(cmob)==0 or len(ccity)==0:
            messagebox.showwarning("Warn!","All feilds must be filled")

        else:
            cursor3=conn.cursor()
            qc = '''
                INSERT INTO CP_Customer_data (c_name, c_gender, c_city, c_contact_num)
                VALUES (%s, %s, %s, %s)
        '''
        vc = (cname,cgen,ccity,cmob)
        cursor3.execute(qc, vc)
        conn.commit()

        cursor3.execute("SELECT * FROM CP_Customer_data")
        for i in cursor3.fetchall():
                print(i)

        cg.set("")
        cn.set("")
        cm.set("")
        cc.set("")
        
    cg = StringVar(value="Male")
    cn=StringVar()
    cm=StringVar()
    cc=StringVar()

    r=Frame(root)
    r.place(relx=0.5, rely=0.5, anchor=CENTER)
   
    Label(r, text="Customer Entry", font=("Times New Roman", 25, "bold"), fg="#0D3C46").grid(columnspan=2, padx=20)
    
    Label(r, text="Enter Customer Name: ", font=("Times New Roman", 15, "bold"), fg="#0D3C46").grid(row=1, column=0, padx=(0,20), pady=10, sticky=W)
    Entry(r, font=("Times New Roman", 15),textvariable=cn, fg="#0D3C46").grid(row=1, column=1, padx=(10,10), pady=10)

    Label(r, text="Select Gender: ", font=("Times New Roman", 15, "bold"), fg="#0D3C46").grid(row=2, column=0, padx=(0,20), pady=10, sticky=W)
    
    Radiobutton(r, text="Male", variable=cg, value="Male",
            font=("Times New Roman", 15, "bold"), fg="#0D3C46").grid(row=3, column=0, padx=(30,0), sticky=W)
    
    Radiobutton(r, text="Female", variable=cg, value="Female",
            font=("Times New Roman", 15, "bold"), fg="#0D3C46").grid(row=3, column=0, padx= (150,0))
    
    Radiobutton(r, text="Prefer not to say", variable=cg, value="Prefer not to say",
            font=("Times New Roman", 15, "bold"), fg="#0D3C46").grid(row=3, column=1)
    
    Label(r, text="Enter Mobile Number: ", font=("Times New Roman", 15, "bold"), fg="#0D3C46").grid(row=5, column=0, padx=(0,20), pady=10, sticky=W)
    Entry(r, font=("Times New Roman", 15),textvariable=cm, fg="#0D3C46").grid(row=5, column=1, padx=(10,10), pady=10)

    Label(r, text="Enter Customer City: ", font=("Times New Roman", 15, "bold"), fg="#0D3C46").grid(row=4, column=0, padx=(0,20), pady=10, sticky=W)
    Entry(r, font=("Times New Roman", 15),textvariable=cc, fg="#0D3C46").grid(row=4, column=1, padx=(10,10), pady=10)

    Button(r, text="Submit", command=submit, font=("Times New Roman", 15, "bold"), fg="#0D3C46",padx=50).grid(row=6, column=1, padx=20, pady=20)
    Button(r, text="Back", command=root.destroy, font=("Times New Roman", 15, "bold"), fg="#0D3C46",padx=50).grid(row=6, column=0, padx=20, pady=20)

    r.mainloop()