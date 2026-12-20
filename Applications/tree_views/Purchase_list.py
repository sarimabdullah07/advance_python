from tkinter import *
from tkinter import ttk

root = Tk()
root.title("Treeview")

Label(root, text="Purachase List", font=("Times New Roman", 25, "bold"), fg="#0D3C46").grid(columnspan=2, padx=20, pady=5)
    
tree = ttk.Treeview(root, columns=("pur_id", "sup_id", "p_id", "pur_QTY", "pur_date"), show="headings")

tree.heading("pur_id", text="Purchase_id")
tree.heading("sup_id", text="Supplier_id")
tree.heading("p_id", text="Product_id")
tree.heading("pur_QTY", text="Quantity")
tree.heading("pur_date", text="Date & Time")

tree.column("pur_id", width=100, anchor=CENTER)
tree.column("sup_id", width=140, anchor=CENTER)
tree.column("p_id", width=100, anchor=CENTER)
tree.column("pur_QTY", width=120, anchor=CENTER)
tree.column("pur_date", width=120, anchor=CENTER)

tree.grid(row=1,column=1,pady=20)

tree.insert("", END, values=())

def show():
    pass

Button(root, text="Populate Data", command=show).grid(row=2,columnspan=3)
root.mainloop()