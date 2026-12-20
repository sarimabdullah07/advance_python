from tkinter import *
from tkinter import ttk

root = Tk()
root.title("Treeview")

Label(root, text="Sales List", font=("Times New Roman", 25, "bold"), fg="#0D3C46").grid(columnspan=2, padx=20, pady=5)
    
tree = ttk.Treeview(root, columns=("s_id", "p_id", "c_id", "sales_QTY", "sales_date"), show="headings")

tree.heading("s_id", text="Sales Id")
tree.heading("p_id", text="Product Name")
tree.heading("c_id", text="Customer id")
tree.heading("sales_QTY", text="sales_QTY")
tree.heading("sales_date", text="sales_date")

tree.column("s_id", width=70, anchor=CENTER)
tree.column("p_id", width=140, anchor=CENTER)
tree.column("c_id", width=100, anchor=CENTER)
tree.column("sales_QTY", width=120, anchor=CENTER)
tree.column("sales_date", width=120, anchor=CENTER)
tree.grid(row=1,column=1,pady=20)

tree.insert("", END, values=())

def show():
    pass

Button(root, text="Populate Data", command=show).grid(row=2,columnspan=3)
root.mainloop()