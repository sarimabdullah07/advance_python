from tkinter import *
from tkinter import ttk

root = Tk()
root.title("Treeview")

tree = ttk.Treeview(root, columns=("ID", "Name", "Age"), show="headings")

tree.heading("ID", text="ID")
tree.heading("Name", text="Name")
tree.heading("Age", text="Age")

tree.column("ID", width=100, anchor=CENTER)
tree.column("Name", width=200, anchor=CENTER)
tree.column("Age", width=100, anchor=CENTER)

tree.pack(pady=20)

tree.insert("", END, values=(1, "Sarim", 20))
tree.insert("", END, values=(2, "Ahmed", 21))
tree.insert("", END, values=(3, "Qasim", 19))

def show():
    selected = tree.selection()
    if selected:
        print(tree.item(selected[0], "values"))

Button(root, text="Show", command=show).pack()
root.mainloop()