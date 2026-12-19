from tkinter import *
from tkinter import ttk

root = Tk()
root.title("Treeview")

Label(root, text="Supplier List", font=("Times New Roman", 25, "bold"), fg="#0D3C46").grid(columnspan=2, padx=20, pady=5)
    
tree = ttk.Treeview(root, columns=("sup_id", "sup_name", "sup_mobile", "sup_Email", "sup_transport_name", "sup_GSTIN"), show="headings")

tree.heading("sup_id", text="sup_name")
tree.heading("sup_name", text="sup_name")
tree.heading("sup_mobile", text="sup_mobile")
tree.heading("sup_Email", text="sup_Email")
tree.heading("sup_transport_name", text="sup_transport_name")
tree.heading("sup_GSTIN", text="sup_GSTIN")


tree.column("sup_id", width=70, anchor=CENTER)
tree.column("sup_name", width=140, anchor=CENTER)
tree.column("sup_mobile", width=100, anchor=CENTER)
tree.column("sup_Email", width=120, anchor=CENTER)
tree.column("sup_transport_name", width=120, anchor=CENTER)
tree.column("sup_GSTIN", width=100, anchor=CENTER)
tree.grid(row=1,column=1,pady=20)

tree.insert("", END, values=())

def show():
    pass

Button(root, text="Populate Data", command=show).grid(row=2,columnspan=3)
root.mainloop()