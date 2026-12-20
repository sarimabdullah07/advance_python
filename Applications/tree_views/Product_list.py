from tkinter import *
from tkinter import ttk

root = Tk()
root.title("Treeview")

Label(root, text="Product List", font=("Times New Roman", 25, "bold"), fg="#0D3C46").grid(columnspan=2, padx=20, pady=5)
    
tree = ttk.Treeview(root, columns=("p_id", "p_name", "p_category", "p_price", "p_description"), show="headings")

tree.heading("p_id", text="Product Id")
tree.heading("p_name", text="Name")
tree.heading("p_category", text="p_category")
tree.heading("p_price", text="p_price")
tree.heading("p_description", text="p_description")

tree.column("p_id", width=70, anchor=CENTER)
tree.column("p_name", width=140, anchor=CENTER)
tree.column("p_category", width=100, anchor=CENTER)
tree.column("p_price", width=120, anchor=CENTER)
tree.column("p_description", width=120, anchor=CENTER)
tree.grid(row=1,column=1,pady=20)

tree.insert("", END, values=())

def show():
    pass

Button(root, text="Populate Data", command=show).grid(row=2,columnspan=3)
root.mainloop()