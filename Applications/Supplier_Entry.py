from tkinter import *
from tkinter import messagebox
from db_Script import conn

def open_supplier_entry():
    r = Tk()
    r.title("Supplier Entry")
    r.geometry("890x700+230+18")
    r.overrideredirect(True)

    def Submit():
        sname = sn.get().strip()
        smoblie = sm.get().strip()
        semail = se.get().strip()
        stransport = st.get().strip()
        sgstin = sg.get().strip()

        if len(sname)==0 or len(smoblie)==0 or len(semail)==0 or len(stransport)==0 or len(sgstin)==0:
            messagebox.showwarning("Error", "All fields must be filled")
        else:
            cursor2 = conn.cursor()
            qsup = "INSERT INTO CP_Supplier_data (sup_name, sup_mobile, sup_Email, sup_transport_name, sup_GSTIN) VALUES (%s, %s, %s, %s, %s)"
            vsup = (sname, smoblie, semail, stransport, sgstin)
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
            messagebox.showinfo("Success", "Supplier data saved successfully!")

    sn = StringVar()
    sm = StringVar()
    se = StringVar()
    st = StringVar()
    sg = StringVar()

    # root ka naam 'root' rakha hai taaki main window 'r' overwrite na ho
    root = Frame(r)
    root.place(relx=0.5, rely=0.5, anchor=CENTER)

    Label(root, text="Supplier Entry", font=("Times New Roman", 25, "bold"), fg="#0D3C46").grid(row=0, columnspan=2, pady=(0, 25))
    
    Label(root, text="Enter Supplier Name:", font=("Times New Roman", 15, "bold"), fg="#0D3C46").grid(row=1, column=0, padx=15, pady=12, sticky=W)
    Entry(root, font=("Times New Roman", 15), fg="#0D3C46", textvariable=sn).grid(row=1, column=1, padx=15, pady=12)

    Label(root, text="Enter Mobile Number:", font=("Times New Roman", 15, "bold"), fg="#0D3C46").grid(row=2, column=0, padx=15, pady=12, sticky=W)
    Entry(root, font=("Times New Roman", 15), fg="#0D3C46", textvariable=sm).grid(row=2, column=1, padx=15, pady=12)

    Label(root, text="Enter Email ID:", font=("Times New Roman", 15, "bold"), fg="#0D3C46").grid(row=3, column=0, padx=15, pady=12, sticky=W)
    Entry(root, font=("Times New Roman", 15), fg="#0D3C46", textvariable=se).grid(row=3, column=1, padx=15, pady=12)

    Label(root, text="Enter Transport Name:", font=("Times New Roman", 15, "bold"), fg="#0D3C46").grid(row=4, column=0, padx=15, pady=12, sticky=W)
    Entry(root, font=("Times New Roman", 15), fg="#0D3C46", textvariable=st).grid(row=4, column=1, padx=15, pady=12)

    Label(root, text="Enter GSTIN No.:", font=("Times New Roman", 15, "bold"), fg="#0D3C46").grid(row=5, column=0, padx=15, pady=12, sticky=W)
    Entry(root, font=("Times New Roman", 15), fg="#0D3C46", textvariable=sg).grid(row=5, column=1, padx=15, pady=12)

    Button(root, text="Submit", font=("Times New Roman", 15, "bold"), fg="#0D3C46", command=Submit, width=15).grid(row=6, column=1, pady=(25, 0))
    Button(root, text="Back", font=("Times New Roman", 15, "bold"), fg="#0D3C46", command=r.destroy, width=15).grid(row=6, column=0, pady=(25, 0))

    r.mainloop()

# open_supplier_entry()