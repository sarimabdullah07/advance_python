from tkinter import *
from tkinter import ttk

root = Tk()
root.title("Treeview")

Label(root, text="Supplier List", font=("Times New Roman", 25, "bold"), fg="#0D3C46").grid(columnspan=2, padx=20, pady=5)
    
tree = ttk.Treeview(root, columns=("c_id", "c_name", "c_gender", "c_city", "c_contact_num"), show="headings")

tree.heading("c_id", text="customer_id")
tree.heading("c_name", text="Name")
tree.heading("c_gender", text="Gender")
tree.heading("c_city", text="City")
tree.heading("c_contact_num", text="Contact Number")

tree.column("c_id", width=100, anchor=CENTER)
tree.column("c_name", width=140, anchor=CENTER)
tree.column("c_gender", width=100, anchor=CENTER)
tree.column("c_city", width=120, anchor=CENTER)
tree.column("c_contact_num", width=120, anchor=CENTER)

tree.grid(row=1,column=1,pady=20)

tree.insert("", END, values=())

def show():
    pass

Button(root, text="Populate Data", command=show).grid(row=2,columnspan=3)
root.mainloop()