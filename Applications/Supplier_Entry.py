from tkinter import *
from tkinter import messagebox
from db_Script import conn

def open_supplier_entry():
    r=Tk()
    r.title("Supplier Entry")
    r.configure(bg="#CAEDF5")

    def Submit():
        sname=sn.get().strip()
        smoblie=sm.get().strip()
        semail=se.get().strip()
        stransport=st.get().strip()
        sgstin=sg.get().strip()

        if len(sname)==0 or len(smoblie)==0 or len(semail)==0 or len(stransport)==0 or len(sgstin)==0:
            messagebox.showwarning("Error", "All feilds must be filled")

        else:
            cursor2=conn.cursor()
            qsup = '''
                INSERT INTO CP_Supplier_data (sup_name, sup_mobile, sup_Email, sup_transport_name, sup_GSTIN)
                VALUES (%s, %s, %s, %s, %s)
            '''
            vsup = (sname,smoblie,semail,stransport,sgstin)
            cursor2.execute(qsup, vsup)
            conn.commit()

            cursor2.execute("SELECT * FROM CP_Supplier_data")
            for i in cursor2.fetchall():
                print(i)

            sn.set("")
            sm.set("")
            se.set("")
            st.set("")
            sg.set("")

    sn=StringVar()
    sm=StringVar()
    se=StringVar()
    st=StringVar()
    sg=StringVar()

    Label(r, text="Supplier Entry", font=("Times New Roman", 25, "bold"), bg= "#CAEDF5", fg="#0D3C46").grid(columnspan=2, padx=20, pady=5)
    
    Label(r, text="Enter Supplier Name: ", font=("Times New Roman", 15, "bold"), bg= "#CAEDF5", fg="#0D3C46").grid(row=1, column=0, padx=(0,20), pady=10)
    Entry(r, font=("Times New Roman", 15), fg="#0D3C46", textvariable=sn).grid(row=1, column=1, padx=(10,10), pady=10)

    Label(r, text="Enter Mobile Number: ", font=("Times New Roman", 15, "bold"), bg= "#CAEDF5", fg="#0D3C46").grid(row=2, column=0, padx=(0,20), pady=10, sticky=W)
    Entry(r, font=("Times New Roman", 15), fg="#0D3C46", textvariable=sm).grid(row=2, column=1, padx=(10,10), pady=10)

    Label(r, text="Enter Email ID: ", font=("Times New Roman", 15, "bold"), bg= "#CAEDF5", fg="#0D3C46").grid(row=3, column=0, padx=(0,20), pady=10, sticky=W)
    Entry(r, font=("Times New Roman", 15), fg="#0D3C46", textvariable=se).grid(row=3, column=1, padx=(10,10), pady=10)

    Label(r, text="Enter Transport Name: ", font=("Times New Roman", 15, "bold"), bg= "#CAEDF5", fg="#0D3C46").grid(row=4, column=0, padx=(0,20), pady=10, sticky=W)
    Entry(r, font=("Times New Roman", 15), fg="#0D3C46", textvariable=st).grid(row=4, column=1, padx=(10,10), pady=10)

    Label(r, text="Enter GSTIN No.: ", font=("Times New Roman", 15, "bold"), bg= "#CAEDF5", fg="#0D3C46").grid(row=5, column=0, padx=(0,20), pady=10, sticky=W)
    Entry(r, font=("Times New Roman", 15), fg="#0D3C46", textvariable=sg).grid(row=5, column=1, padx=(10,10), pady=10)

    Button(r, text="Submit", font=("Times New Roman", 15, "bold"), bg= "#F3F8F9", fg="#0D3C46",command=Submit).grid(row=6, columnspan=2, padx=20, pady=20)
