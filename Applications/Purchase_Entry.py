from tkinter import *

def open_purchase_entry():
    r = Tk()
    r.title("Purchase Entry")
    r.configure(bg="#CAEDF5")
   
    Label(r, text="Purchase Entry", font=("Times New Roman", 25, "bold"), bg= "#CAEDF5", fg="#0D3C46").grid(columnspan=2, padx=20, pady=5)
    
    Label(r, text="Enter Supplier ID: ", font=("Times New Roman", 15, "bold"), bg= "#CAEDF5", fg="#0D3C46").grid(row=1, column=0, padx=(0,20), pady=10, sticky=W)
    Entry(r, font=("Times New Roman", 15), fg="#0D3C46").grid(row=1, column=1, padx=(10,10), pady=10)

    Label(r, text="Enter Product ID: ", font=("Times New Roman", 15, "bold"), bg= "#CAEDF5", fg="#0D3C46").grid(row=2, column=0, padx=(0,20), pady=10, sticky=W)
    Entry(r, font=("Times New Roman", 15), fg="#0D3C46").grid(row=2, column=1, padx=(10,10), pady=10)

    Label(r, text="Enter Product Quantity: ", font=("Times New Roman", 15, "bold"), bg= "#CAEDF5", fg="#0D3C46").grid(row=3, column=0, padx=(0,20), pady=10, sticky=W)
    Entry(r, font=("Times New Roman", 15), fg="#0D3C46").grid(row=3, column=1, padx=(10,10), pady=10)
    
    Button(r, text="Buy Products", font=("Times New Roman", 15, "bold"), bg= "#F3F8F9", fg="#0D3C46").grid(row=4, columnspan=2, padx=20, pady=20)

