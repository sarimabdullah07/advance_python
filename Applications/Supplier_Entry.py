from tkinter import *

def open_supplier_entry():
    r=Tk()
    r.title("Supplier Entry")
    r.configure(bg="#CAEDF5")

    def Submit():
        print("Name: ",cn.get())
        print("Mobile: ",cm.get())
        print("Email: ",ce.get())
        print("Transport: ",tn.get())

    cn=StringVar()
    cm=StringVar()
    ce=StringVar()
    tn=StringVar()

    Label(r, text="Supplier Entry", font=("Times New Roman", 25, "bold"), bg= "#CAEDF5", fg="#0D3C46").grid(columnspan=2, padx=20, pady=5)
    
    Label(r, text="Enter Supplier Name: ", font=("Times New Roman", 15, "bold"), bg= "#CAEDF5", fg="#0D3C46").grid(row=1, column=0, padx=(0,20), pady=10)
    Entry(r, font=("Times New Roman", 15), fg="#0D3C46", textvariable=cn).grid(row=1, column=1, padx=(10,10), pady=10)

    Label(r, text="Enter Mobile Number: ", font=("Times New Roman", 15, "bold"), bg= "#CAEDF5", fg="#0D3C46").grid(row=2, column=0, padx=(0,20), pady=10, sticky=W)
    Entry(r, font=("Times New Roman", 15), fg="#0D3C46", textvariable=cm).grid(row=2, column=1, padx=(10,10), pady=10)

    Label(r, text="Enter Email ID: ", font=("Times New Roman", 15, "bold"), bg= "#CAEDF5", fg="#0D3C46").grid(row=3, column=0, padx=(0,20), pady=10, sticky=W)
    Entry(r, font=("Times New Roman", 15), fg="#0D3C46", textvariable=ce).grid(row=3, column=1, padx=(10,10), pady=10)

    Label(r, text="Enter Transport Name: ", font=("Times New Roman", 15, "bold"), bg= "#CAEDF5", fg="#0D3C46").grid(row=4, column=0, padx=(0,20), pady=10, sticky=W)
    Entry(r, font=("Times New Roman", 15), fg="#0D3C46", textvariable=tn).grid(row=4, column=1, padx=(10,10), pady=10)

    Label(r, text="Enter GSTIN No.: ", font=("Times New Roman", 15, "bold"), bg= "#CAEDF5", fg="#0D3C46").grid(row=5, column=0, padx=(0,20), pady=10, sticky=W)
    Entry(r, font=("Times New Roman", 15), fg="#0D3C46", textvariable=tn).grid(row=5, column=1, padx=(10,10), pady=10)

    Button(r, text="Submit", font=("Times New Roman", 15, "bold"), bg= "#F3F8F9", fg="#0D3C46",command=Submit).grid(row=6, columnspan=2, padx=20, pady=20)